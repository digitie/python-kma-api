"""기상청 단기예보 공개 API 클라이언트."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from typing import Any, NoReturn

import httpx

from ._credentials import DATA_GOKR_ENV_NAMES, first_env_value, normalize_api_key
from ._http import (
    NO_DATA_RESULT_CODE,
    build_async_client,
    empty_kma_body,
    get_with_retries,
    raise_for_kma_http_error,
    raise_for_kma_network_error,
    raise_for_kma_result_code,
    raise_for_kma_xml_error_body,
    validate_async_session,
)
from ._parsing import kma_int_or_none as _kma_int_or_none
from ._parsing import kma_value_or_none as _kma_value_or_none
from ._ratelimit import AsyncTokenBucket
from ._redact import credential_values, redact_exception
from ._schema import (
    EndpointSchema,
    SchemaDriftMode,
    check_schema_drift,
    validate_schema_drift_mode,
)
from .codes import label_for, normalize_value, parse_amount
from .enums import KmaEndpoint, WeatherCategory, coerce_category, enum_value
from .exceptions import KmaError, KmaParseError
from .grid import validate_grid
from .locations import LocationInput, normalize_location
from .metadata import PaginationReceipt, ResponseMetadata, make_response_metadata
from .missing import is_missing
from .models import ForecastItem, WeatherSnapshot
from .pagination import has_next_page
from .time_utils import (
    as_kst,
    latest_ultra_srt_fcst_base,
    latest_ultra_srt_ncst_base,
    latest_vilage_base,
    parse_kma_datetime,
)

DEFAULT_BASE_URL = "https://apis.data.go.kr/1360000/VilageFcstInfoService_2.0"
SERVICE_NAME = "VilageFcstInfoService_2.0"

#: Safety cap on how many pages one grid's forecast may take. At 1,000 rows
#: per page this has never needed more than one in practice; the cap exists to
#: turn a data.go.kr response that never reports itself as the last page into
#: a clear error instead of an unbounded loop.
_MAX_FETCH_PAGES = 20

#: 초단기실황 ``now()``가 읽는 category 코드. 한두 category가 빠지는 것은 결측으로
#: 보고, 읽는 코드가 하나도 없을 때만 코드 체계 변경으로 본다. 실황은 SKY를 보내지
#: 않으므로(활용가이드: T1H·RN1·UUU·VVV·REH·PTY·VEC·WSD) SKY는 세지 않는다.
_NCST_CATEGORY_SCHEMA = EndpointSchema(
    expected={
        "category_codes": (
            WeatherCategory.CURRENT_TEMPERATURE.value,
            WeatherCategory.HUMIDITY.value,
            WeatherCategory.WIND_SPEED.value,
            WeatherCategory.WIND_DIRECTION.value,
            WeatherCategory.ONE_HOUR_RAIN.value,
            WeatherCategory.PRECIPITATION_TYPE.value,
        ),
    },
    optional={"other_codes": (WeatherCategory.SKY.value, "UUU", "VVV")},
)


@dataclass(frozen=True)
class _KmaBody:
    body: Mapping[str, Any]
    metadata: ResponseMetadata
    no_data: bool = False


@dataclass(frozen=True)
class _FetchedItems:
    items: list[Mapping[str, Any]]
    metadata: ResponseMetadata


class KmaClient:
    """기상청 `VilageFcstInfoService_2.0` endpoint 클라이언트."""

    def __init__(
        self,
        service_key: str,
        *,
        timeout: float = 10,
        retries: int = 3,
        base_url: str | None = None,
        session: Any | None = None,
        max_rps: float = 5.0,
        rate_limiter: AsyncTokenBucket | None = None,
        schema_drift: SchemaDriftMode = "raise",
    ) -> None:
        self.service_key = normalize_api_key(service_key, field_name="service_key")
        self.schema_drift: SchemaDriftMode = validate_schema_drift_mode(schema_drift)
        self.timeout = timeout
        self.retries = retries
        self.base_url = (base_url or DEFAULT_BASE_URL).rstrip("/")
        self._session = session
        self._owns_session = session is None
        validate_async_session(session)
        self.rate_limiter = rate_limiter if rate_limiter is not None else AsyncTokenBucket(max_rps)
        self.closed = False
        self.forecast: ForecastService = ForecastService(self)

    def _ensure_open(self) -> None:
        if self.closed:
            raise RuntimeError("client is closed")

    @property
    def session(self) -> Any:
        return self._get_session()

    async def aclose(self) -> None:
        if not self.closed:
            self.closed = True
            if self._owns_session and self._session is not None:
                close = getattr(self._session, "aclose", None)
                if callable(close):
                    await close()

    @classmethod
    def from_env(cls, name: str = "DATA_GO_KR_SERVICE_KEY", **kwargs: Any) -> KmaClient:
        names = (
            DATA_GOKR_ENV_NAMES
            if name == "DATA_GO_KR_SERVICE_KEY"
            else (name, *DATA_GOKR_ENV_NAMES)
        )
        service_key = first_env_value(names)
        return cls(service_key=service_key, **kwargs)

    async def __aenter__(self) -> KmaClient:
        self._ensure_open()
        return self

    async def __aexit__(self, *_exc: object) -> None:
        await self.aclose()

    async def now(
        self,
        *,
        location: LocationInput | None = None,
        lat: float | None = None,
        lon: float | None = None,
        nx: int | None = None,
        ny: int | None = None,
        when: datetime | None = None,
    ) -> WeatherSnapshot:
        """Asynchronously fetch `getUltraSrtNcst` observations."""

        grid_x, grid_y = self._coordinates(
            location=location,
            lat=lat,
            lon=lon,
            nx=nx,
            ny=ny,
        )
        base_date, base_time = latest_ultra_srt_ncst_base(when)
        fetched = await self._fetch_items(
            KmaEndpoint.ULTRA_SRT_NCST,
            base_date=base_date,
            base_time=base_time,
            nx=grid_x,
            ny=grid_y,
        )
        items = fetched.items
        check_schema_drift(items, KmaEndpoint.ULTRA_SRT_NCST.value, mode=self.schema_drift)
        by_category = {str(item.get("category")): item.get("obsrValue") for item in items}
        if items:
            # category 코드가 바뀌면 값이 조용히 None이 된다. 코드도 키처럼 본다.
            check_schema_drift(
                [by_category],
                f"{KmaEndpoint.ULTRA_SRT_NCST.value}#category",
                mode=self.schema_drift,
                schema=_NCST_CATEGORY_SCHEMA,
            )
        raw = {"items": items, "by_category": by_category}

        return WeatherSnapshot(
            observed_at=parse_kma_datetime(base_date, base_time),
            nx=grid_x,
            ny=grid_y,
            # 활용가이드: |v| >= 900은 Missing(관측 없음) -- 측정값으로 싣지 않는다.
            temperature=_kma_value_or_none(
                by_category.get(WeatherCategory.CURRENT_TEMPERATURE.value)
            ),
            humidity=_kma_int_or_none(by_category.get(WeatherCategory.HUMIDITY.value)),
            wind_speed=_kma_value_or_none(by_category.get(WeatherCategory.WIND_SPEED.value)),
            wind_direction=_kma_int_or_none(by_category.get(WeatherCategory.WIND_DIRECTION.value)),
            precipitation=_observed_amount(by_category.get(WeatherCategory.ONE_HOUR_RAIN.value)),
            sky_label=label_for(
                WeatherCategory.SKY,
                by_category.get(WeatherCategory.SKY.value),
                endpoint=KmaEndpoint.ULTRA_SRT_NCST,
            ),
            precipitation_label=label_for(
                WeatherCategory.PRECIPITATION_TYPE,
                by_category.get(WeatherCategory.PRECIPITATION_TYPE.value),
                endpoint=KmaEndpoint.ULTRA_SRT_NCST,
            ),
            raw=raw,
            metadata=fetched.metadata,
        )

    async def forecast_short(
        self,
        *,
        location: LocationInput | None = None,
        lat: float | None = None,
        lon: float | None = None,
        nx: int | None = None,
        ny: int | None = None,
        when: datetime | None = None,
    ) -> list[ForecastItem]:
        """Asynchronously fetch `getUltraSrtFcst` forecast items."""
        try:
            grid_x, grid_y = self._coordinates(
                location=location,
                lat=lat,
                lon=lon,
                nx=nx,
                ny=ny,
            )
            base_date, base_time = latest_ultra_srt_fcst_base(when)
            fetched = await self._fetch_items(
                KmaEndpoint.ULTRA_SRT_FCST,
                base_date=base_date,
                base_time=base_time,
                nx=grid_x,
                ny=grid_y,
            )
            check_schema_drift(
                fetched.items, KmaEndpoint.ULTRA_SRT_FCST.value, mode=self.schema_drift
            )
            return [
                _forecast_item(item, KmaEndpoint.ULTRA_SRT_FCST, metadata=fetched.metadata)
                for item in fetched.items
            ]
        except KmaError as exc:
            redact_exception(exc, self.service_key, *credential_values(None))
            raise exc from None

    async def _forecast_vilage(
        self,
        *,
        location: LocationInput | None = None,
        lat: float | None = None,
        lon: float | None = None,
        nx: int | None = None,
        ny: int | None = None,
        when: datetime | None = None,
    ) -> list[ForecastItem]:
        """Asynchronously fetch `getVilageFcst` forecast items."""
        try:
            grid_x, grid_y = self._coordinates(
                location=location,
                lat=lat,
                lon=lon,
                nx=nx,
                ny=ny,
            )
            base_date, base_time = latest_vilage_base(when)
            fetched = await self._fetch_items(
                KmaEndpoint.VILAGE_FCST,
                base_date=base_date,
                base_time=base_time,
                nx=grid_x,
                ny=grid_y,
            )
            check_schema_drift(
                fetched.items, KmaEndpoint.VILAGE_FCST.value, mode=self.schema_drift
            )
            return [
                _forecast_item(item, KmaEndpoint.VILAGE_FCST, metadata=fetched.metadata)
                for item in fetched.items
            ]
        except KmaError as exc:
            redact_exception(exc, self.service_key, *credential_values(None))
            raise exc from None

    async def version(self, ftype: str, when: datetime) -> Mapping[str, Any]:
        """Asynchronously fetch `getFcstVersion` metadata."""

        when_kst = as_kst(when)
        base_date = when_kst.strftime("%Y%m%d")
        base_time = when_kst.strftime("%H%M")
        return await self._request(
            KmaEndpoint.FCST_VERSION,
            {
                "ftype": ftype,
                "basedatetime": f"{base_date}{base_time}",
            },
        )

    def _coordinates(
        self,
        *,
        location: LocationInput | None,
        lat: float | None,
        lon: float | None,
        nx: int | None,
        ny: int | None,
    ) -> tuple[int, int]:
        grid = normalize_location(location, lat=lat, lon=lon, nx=nx, ny=ny)
        return grid.nx, grid.ny

    async def _fetch_items(
        self,
        endpoint: str | KmaEndpoint,
        *,
        base_date: str,
        base_time: str,
        nx: int,
        ny: int,
    ) -> _FetchedItems:
        """한 격자의 모든 페이지를 모으고 명시한 원천 개수와 대조한다."""
        endpoint_name = enum_value(endpoint)
        items: list[Mapping[str, Any]] = []
        metadata: ResponseMetadata | None = None
        expected_total: int | None = None
        expected_page_size: int | None = None
        complete = True
        page_no = 1
        while True:
            response = await self._request_with_metadata(
                endpoint,
                {
                    "base_date": base_date,
                    "base_time": base_time,
                    "nx": nx,
                    "ny": ny,
                    "pageNo": page_no,
                },
            )
            if metadata is None:
                metadata = response.metadata
            page_items = _page_items(response.body, endpoint_name)
            if response.no_data:
                # 명시 NO_DATA(03)는 정상 빈 결과다. 중간 페이지 NO_DATA는 전체 일관성 오류다.
                if page_no != 1 or items:
                    _pagination_error(endpoint_name, "중간 페이지가 NO_DATA로 바뀌었습니다")
                expected_total = 0
                break
            total = _pagination_integer(response.body, "totalCount", endpoint_name, minimum=0)
            echoed_page = _pagination_integer(response.body, "pageNo", endpoint_name, minimum=1)
            page_size = _pagination_integer(response.body, "numOfRows", endpoint_name, minimum=1)
            if echoed_page is not None and echoed_page != page_no:
                _pagination_error(endpoint_name, "응답 pageNo가 요청과 다릅니다")
            if total is None or echoed_page is None or page_size is None:
                complete = False
            if total is not None:
                if expected_total is not None and expected_total != total:
                    _pagination_error(endpoint_name, "페이지 사이 totalCount가 달라졌습니다")
                expected_total = total
            if page_size is not None:
                if expected_page_size is not None and expected_page_size != page_size:
                    _pagination_error(endpoint_name, "페이지 사이 numOfRows가 달라졌습니다")
                if len(page_items) > page_size:
                    _pagination_error(endpoint_name, "응답 행 수가 numOfRows를 넘었습니다")
                expected_page_size = page_size
            if total is not None and page_size is not None:
                expected_rows = min(page_size, max(0, total - (page_no - 1) * page_size))
                if len(page_items) != expected_rows:
                    _pagination_error(
                        endpoint_name, "현재 페이지 행 수가 totalCount/numOfRows와 다릅니다"
                    )
            items.extend(page_items)
            if expected_total is not None and len(items) > expected_total:
                _pagination_error(endpoint_name, "실제 행 수가 totalCount를 넘었습니다")
            if not has_next_page(response.body):
                break
            page_no += 1
            if page_no > _MAX_FETCH_PAGES:
                _pagination_error(endpoint_name, "페이지 수집 상한에 도달했습니다")
        assert metadata is not None
        if expected_total is not None and len(items) != expected_total:
            _pagination_error(endpoint_name, "실제 행 수와 totalCount가 일치하지 않습니다")
        receipt = PaginationReceipt(
            expected_total_count=expected_total,
            received_item_count=len(items),
            page_count=page_no,
            complete=complete and expected_total is not None,
        )
        return _FetchedItems(items, metadata.model_copy(update={"pagination": receipt}))

    async def _request(
        self,
        endpoint: str | KmaEndpoint,
        params: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        return (await self._request_with_metadata(endpoint, params)).body

    async def _request_with_metadata(
        self,
        endpoint: str | KmaEndpoint,
        params: Mapping[str, Any],
    ) -> _KmaBody:
        try:
            endpoint_name = enum_value(endpoint)
            request_params: dict[str, Any] = {
                "serviceKey": self.service_key,
                "pageNo": 1,
                "numOfRows": 1000,
                "dataType": "JSON",
            }
            request_params.update(params)
            metadata = make_response_metadata(
                provider="data.go.kr",
                service_name=SERVICE_NAME,
                endpoint=endpoint_name,
                request_params=request_params,
                base_date=str(request_params.get("base_date"))
                if request_params.get("base_date") is not None
                else None,
                base_time=str(request_params.get("base_time"))
                if request_params.get("base_time") is not None
                else None,
            )

            try:
                response = await get_with_retries(
                    self._get_session(),
                    f"{self.base_url}/{endpoint_name}",
                    params=request_params,
                    timeout=self.timeout,
                    retries=self.retries,
                    rate_limiter=self.rate_limiter,
                    ensure_open=self._ensure_open,
                )
            except httpx.HTTPStatusError as exc:
                raise_for_kma_http_error(
                    exc,
                    provider="data.go.kr",
                    endpoint=endpoint_name,
                    label="KMA",
                )
            except httpx.RequestError:
                raise_for_kma_network_error(
                    provider="data.go.kr",
                    endpoint=endpoint_name,
                    label="KMA",
                )

            return _parse_kma_body(response, endpoint_name, metadata)
        except KmaError as exc:
            redact_exception(exc, self.service_key, *credential_values(params))
            raise exc from None

    def _get_session(self) -> Any:
        self._ensure_open()
        if self._session is None:
            self._session = build_async_client()
        return self._session


class ForecastService:
    """Async service facade for KMA short-term forecast endpoints."""

    def __init__(self, client: KmaClient) -> None:
        self._client = client

    async def __call__(
        self,
        *,
        location: LocationInput | None = None,
        lat: float | None = None,
        lon: float | None = None,
        nx: int | None = None,
        ny: int | None = None,
        when: datetime | None = None,
    ) -> list[ForecastItem]:
        return await self.vilage(
            location=location,
            lat=lat,
            lon=lon,
            nx=nx,
            ny=ny,
            when=when,
        )

    async def now(
        self,
        *,
        location: LocationInput | None = None,
        lat: float | None = None,
        lon: float | None = None,
        nx: int | None = None,
        ny: int | None = None,
        when: datetime | None = None,
    ) -> WeatherSnapshot:
        return await self._client.now(
            location=location,
            lat=lat,
            lon=lon,
            nx=nx,
            ny=ny,
            when=when,
        )

    async def short(
        self,
        *,
        location: LocationInput | None = None,
        lat: float | None = None,
        lon: float | None = None,
        nx: int | None = None,
        ny: int | None = None,
        when: datetime | None = None,
    ) -> list[ForecastItem]:
        return await self._client.forecast_short(
            location=location,
            lat=lat,
            lon=lon,
            nx=nx,
            ny=ny,
            when=when,
        )

    async def vilage(
        self,
        *,
        location: LocationInput | None = None,
        lat: float | None = None,
        lon: float | None = None,
        nx: int | None = None,
        ny: int | None = None,
        when: datetime | None = None,
    ) -> list[ForecastItem]:
        return await self._client._forecast_vilage(
            location=location,
            lat=lat,
            lon=lon,
            nx=nx,
            ny=ny,
            when=when,
        )

    async def version(self, ftype: str, when: datetime) -> Mapping[str, Any]:
        return await self._client.version(ftype, when)


def _parse_kma_body(response: Any, endpoint_name: str, metadata: ResponseMetadata) -> _KmaBody:
    try:
        payload = response.json()
        envelope = payload["response"]
        header = envelope["header"]
        body = envelope.get("body", {})
    except (ValueError, KeyError, TypeError) as exc:
        if raise_for_kma_xml_error_body(
            str(getattr(response, "text", "")),
            provider="data.go.kr",
            endpoint=endpoint_name,
            label="KMA",
        ):
            return _KmaBody(empty_kma_body(), metadata, no_data=True)
        raise KmaParseError(
            "KMA response was not valid JSON in the expected shape",
            provider="data.go.kr",
            endpoint=endpoint_name,
            status_code=response.status_code,
            failure_kind="parse",
            retryable=False,
        ) from exc

    if not isinstance(header, Mapping):
        raise KmaParseError(
            "KMA response header was not an object",
            provider="data.go.kr",
            endpoint=endpoint_name,
            status_code=response.status_code,
            failure_kind="parse",
            retryable=False,
        )
    code = str(header.get("resultCode", ""))
    message = str(header.get("resultMsg", ""))
    if code == NO_DATA_RESULT_CODE:
        # NO_DATA는 "조회 결과 없음" — 오류가 아니라 정상적인 빈 결과다.
        return _KmaBody(
            empty_kma_body(body if isinstance(body, Mapping) else None), metadata, no_data=True
        )
    if code != "00":
        _raise_for_result_code(code, message, endpoint=endpoint_name)
    if not isinstance(body, Mapping):
        raise KmaParseError(
            "KMA response body was not an object",
            provider="data.go.kr",
            endpoint=endpoint_name,
            status_code=response.status_code,
            failure_kind="parse",
            retryable=False,
        )
    return _KmaBody(body, metadata)


def _pagination_error(endpoint: str, message: str) -> NoReturn:
    raise KmaParseError(
        "KMA pagination: " + message,
        provider="data.go.kr",
        endpoint=endpoint,
        failure_kind="parse",
        retryable=False,
    )


def _pagination_integer(
    body: Mapping[str, Any],
    name: str,
    endpoint: str,
    *,
    minimum: int,
) -> int | None:
    value = body.get(name)
    if value is None:
        return None
    if type(value) is int:
        parsed = value
    elif (
        isinstance(value, str)
        and len(value.strip()) <= 20
        and value.strip().isascii()
        and value.strip().isdigit()
    ):
        parsed = int(value.strip())
    else:
        _pagination_error(endpoint, "페이지 metadata가 정수가 아닙니다: " + name)
    if parsed < minimum:
        _pagination_error(endpoint, "페이지 metadata 범위가 잘못됐습니다: " + name)
    return parsed


def _page_items(body: Mapping[str, Any], endpoint_name: str) -> list[Mapping[str, Any]]:
    """Extract one page's ``items.item`` list, raising the same parse errors
    ``_fetch_items`` always has for a shape it doesn't recognise."""
    try:
        items = body["items"]["item"]
    except (KeyError, TypeError) as exc:
        raise KmaParseError(
            "KMA response did not contain items.item",
            provider="data.go.kr",
            endpoint=endpoint_name,
            failure_kind="parse",
            retryable=False,
        ) from exc
    if isinstance(items, Mapping):
        return [items]
    if not isinstance(items, list):
        raise KmaParseError(
            "KMA response items.item was not a list",
            provider="data.go.kr",
            endpoint=endpoint_name,
            failure_kind="parse",
            retryable=False,
        )
    if any(not isinstance(item, Mapping) for item in items):
        _pagination_error(endpoint_name, "items.item에 객체가 아닌 행이 있습니다")
    return items


def _observed_amount(value: object) -> float | None:
    """``RN1`` 관측값. Missing 센티널·빈 값이면 ``None``, 그 밖에는 `parse_amount`."""

    if value is not None and is_missing(str(value)):
        return None
    return parse_amount(value)


def _forecast_item(
    item: Mapping[str, Any],
    endpoint: str | KmaEndpoint,
    *,
    metadata: ResponseMetadata | None = None,
) -> ForecastItem:
    try:
        category = coerce_category(item["category"])
        value = item.get("fcstValue")
        nx = int(item["nx"])
        ny = int(item["ny"])
        validate_grid(nx, ny)
        return ForecastItem(
            base_at=parse_kma_datetime(str(item["baseDate"]), str(item["baseTime"])),
            forecast_at=parse_kma_datetime(str(item["fcstDate"]), str(item["fcstTime"])),
            nx=nx,
            ny=ny,
            category=category,
            value=normalize_value(category, value),
            label=label_for(category, value, endpoint=endpoint),
            raw=dict(item),
            metadata=metadata,
        )
    except (KeyError, TypeError, ValueError) as exc:
        raise KmaParseError(
            f"Malformed KMA forecast item: {item!r}",
            provider="data.go.kr",
            endpoint=enum_value(endpoint),
            failure_kind="parse",
            retryable=False,
        ) from exc


def _raise_for_result_code(code: str, message: str, *, endpoint: str) -> None:
    raise_for_kma_result_code(
        code,
        message,
        provider="data.go.kr",
        endpoint=endpoint,
        label="KMA",
    )
