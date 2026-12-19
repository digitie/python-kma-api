from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from pathlib import Path
from typing import Any

import httpx
import pytest

import kma
from kma import (
    ApiHubClient,
    ApiHubGeneratedClient,
    ApiHubResponse,
    DataGoKrClient,
    KmaAuthError,
    KmaParseError,
    KmaValidationError,
    PaginationLimitWarning,
    api_catalog,
    normalize_location,
    save_fixture,
    to_grid,
)
from kma._http import (
    _CREDENTIAL_PARAMS,
    MAX_RETRY_AFTER_SECONDS,
    _retry_after_seconds,
    register_credential_param,
)
from kma._parsing import float_or_none, int_or_none, kma_value_or_none
from kma.codes import normalize_value
from kma.pagination import _int_from_body


class _JsonSession:
    def __init__(self, payloads: list[tuple[int, bytes, str]]) -> None:
        self._payloads = list(payloads)

    async def get(self, url: str, *, params: Any = None, timeout: float = 10) -> httpx.Response:
        status_code, content, content_type = self._payloads.pop(0)
        request = httpx.Request("GET", url, params=params)
        return httpx.Response(
            status_code,
            content=content,
            headers={"content-type": content_type},
            request=request,
        )


def test_save_fixture_blocks_path_traversal_and_redacts_parsed_processed(tmp_path: Path) -> None:
    for bad_name in ("../escape", "a/b", r"a\b", "..", ".", "", "C:drive", str(tmp_path / "abs")):
        with pytest.raises(ValueError, match="Invalid function_name"):
            save_fixture(
                base_dir=tmp_path,
                function_name=bad_name,
                case_name="ok",
                description="desc",
                input_data={},
                request_data={},
                response_data={},
                parsed_result={},
                processed_result={},
            )

    path = save_fixture(
        base_dir=tmp_path,
        function_name="KmaClient.forecast_short",
        case_name="redact-check",
        description="check parsed/processed redaction",
        input_data={"serviceKey": "SECRET_INPUT"},
        request_data={"url": "https://example.test?serviceKey=SECRET_REQ"},
        response_data={"authKey": "SECRET_RESP"},
        parsed_result={
            "authKey": "SECRET_PARSED",
            "url": "https://apihub.kma.go.kr/api/x?authKey=SECRET_PARSED_URL&a=1",
        },
        processed_result=[
            {"service_key": "SECRET_PROC", "note": "url=https://x?serviceKey=SECRET_PROC_URL"}
        ],
    )
    text = path.read_text(encoding="utf-8")
    for secret in (
        "SECRET_INPUT",
        "SECRET_REQ",
        "SECRET_RESP",
        "SECRET_PARSED",
        "SECRET_PARSED_URL",
        "SECRET_PROC",
        "SECRET_PROC_URL",
    ):
        assert secret not in text
    data = json.loads(text)
    assert data["parsed"]["authKey"] == "<REDACTED>"
    assert data["processed"][0]["service_key"] == "<REDACTED>"


@pytest.mark.parametrize(
    ("content", "content_type"),
    [
        (
            json.dumps(
                {"response": {"header": {"resultCode": "03", "resultMsg": "NO_DATA"}}}
            ).encode("utf-8"),
            "application/json",
        ),
        (
            json.dumps(
                {
                    "response": {
                        "header": {"resultCode": "03", "resultMsg": "NO_DATA"},
                        "body": None,
                    }
                }
            ).encode("utf-8"),
            "application/json",
        ),
        (
            (
                b"<OpenAPI_ServiceResponse><cmmMsgHeader>"
                b"<returnReasonCode>03</returnReasonCode>"
                b"<returnAuthMsg>NO_DATA</returnAuthMsg>"
                b"</cmmMsgHeader></OpenAPI_ServiceResponse>"
            ),
            "application/xml",
        ),
    ],
)
async def test_apihub_iter_pages_normalizes_no_data_03(content: bytes, content_type: str) -> None:
    session = _JsonSession([(200, content, content_type)])
    client = ApiHubClient("secret-key", session=session)
    pages = [body async for body in client.iter_pages("FcstZoneInfoService", "getFcstZoneCd")]
    assert len(pages) == 1
    assert pages[0]["totalCount"] == 0
    assert pages[0]["items"] == {"item": []}


@pytest.mark.parametrize(
    "payload",
    [
        {"response": {"header": None}},
        {"response": {"header": ["bad"]}},
        {"response": None},
        {"response": {"header": {"resultCode": "00"}, "body": {"items": {"item": ["not-a-dict"]}}}},
    ],
)
async def test_datagokr_malformed_envelopes_raise_kma_parse_error(payload: dict[str, Any]) -> None:
    session = _JsonSession([(200, json.dumps(payload).encode("utf-8"), "application/json")])
    client = DataGoKrClient("secret-key", session=session)
    with pytest.raises(KmaParseError):
        await client.items("VilageFcstInfoService_2.0", "getUltraSrtNcst")


async def test_path_segment_and_url_injection_validation() -> None:
    session = _JsonSession([])
    hub = ApiHubClient("secret-key", session=session)
    for bad_path in (
        "/api/../secret",
        "/api/typ01/./x.php",
        "/api/typ01/url/x.php?a=1",
        "/api/typ01/url/x.php#frag",
        r"/api/typ01\evil",
    ):
        with pytest.raises(ValueError):
            await hub.request_path(bad_path)

    for bad_svc, bad_op in (
        ("../evil", "op"),
        ("svc", "op?x=1"),
        ("svc", "op#frag"),
        ("", "op"),
        ("svc/sub", "op"),
    ):
        with pytest.raises(ValueError):
            await hub.open_api(bad_svc, bad_op)

    dg = DataGoKrClient("secret-key", session=session)
    for bad_svc, bad_op in (
        ("../evil", "op"),
        ("svc", "op?x=1"),
        ("svc", "op#frag"),
        ("", "op"),
        ("svc", "   "),
    ):
        with pytest.raises(ValueError):
            await dg.request(bad_svc, bad_op)


async def test_apihub_generated_structured_endpoint_checks_result_code() -> None:
    structured = next(ep for ep in kma.APIHUB_ENDPOINTS if ep.response_kind == "structured")
    error_body = json.dumps(
        {
            "response": {
                "header": {
                    "resultCode": "20",
                    "resultMsg": "SERVICE ACCESS DENIED authKey=SUPER_SECRET",
                }
            }
        }
    ).encode("utf-8")
    session = _JsonSession([(200, error_body, "application/json")])
    client = ApiHubGeneratedClient("SUPER_SECRET", session=session)
    with pytest.raises(KmaAuthError) as exc_info:
        await client.call_endpoint(structured.name)
    assert "SUPER_SECRET" not in str(exc_info.value)


def test_retry_after_seconds_is_capped() -> None:
    req = httpx.Request("GET", "https://example.test")
    resp_huge = httpx.Response(429, headers={"Retry-After": "999999"}, request=req)
    assert _retry_after_seconds(resp_huge) == MAX_RETRY_AFTER_SECONDS

    far_future = format_datetime(datetime.now(timezone.utc) + timedelta(days=30), usegmt=True)
    resp_date = httpx.Response(429, headers={"Retry-After": far_future}, request=req)
    assert _retry_after_seconds(resp_date) == MAX_RETRY_AFTER_SECONDS


def test_datagokr_rejects_whitespace_service_key_param() -> None:
    with pytest.raises(ValueError, match="service_key_param"):
        DataGoKrClient("secret-key", service_key_param="   ")
    register_credential_param("   ")
    assert "" not in _CREDENTIAL_PARAMS


def test_apihub_response_text_decoding_and_charset_fallbacks() -> None:
    # CP949 extended Hangul ("뷁") is not in pure EUC-KR; euc-kr header must map to cp949.
    cp949_bytes = "뷁 기상청".encode("cp949")
    resp_euckr = ApiHubResponse(
        url="https://apihub.kma.go.kr/api/test",
        status_code=200,
        content_type="text/plain; charset=euc-kr",
        content=cp949_bytes,
    )
    assert resp_euckr.text == "뷁 기상청"

    # Missing charset with CP949 bytes should fall back to cp949 cleanly.
    resp_no_charset = ApiHubResponse(
        url="https://apihub.kma.go.kr/api/test",
        status_code=200,
        content_type="text/plain",
        content=cp949_bytes,
    )
    assert resp_no_charset.text == "뷁 기상청"

    # Unknown / punctuated charset must not raise LookupError.
    resp_bad_charset = ApiHubResponse(
        url="https://apihub.kma.go.kr/api/test",
        status_code=200,
        content_type="text/plain; charset=not-a-real-charset,",
        content="정상".encode(),
    )
    assert resp_bad_charset.text == "정상"


def test_non_finite_numeric_parsing_is_safe() -> None:
    for bad in ("inf", "-inf", "Infinity", "NaN", "nan"):
        assert float_or_none(bad) is None
        assert int_or_none(bad) is None
        assert kma_value_or_none(bad) is None
        assert normalize_value("TMP", bad) is None
        assert _int_from_body({"totalCount": bad}, "totalCount", default=7) == 7


def test_catalog_tour_params_and_mid_sea_default_reg_id() -> None:
    rows = {(row.service, row.operation): row for row in api_catalog(gateway="datagokr")}
    tour_fcst = rows[("TourStnInfoService1", "getTourStnVilageFcst1")]
    assert tour_fcst.required_params == ("COURSE_ID", "CURRENT_DATE", "HOUR")
    assert tour_fcst.param_defaults["COURSE_ID"] == "1"

    tour_clm = rows[("TourStnInfoService1", "getCityTourClmIdx1")]
    assert tour_clm.required_params == ("CITY_AREA_ID", "CURRENT_DATE", "DAY")

    mid_sea = rows[("MidFcstInfoService", "getMidSeaFcst")]
    assert mid_sea.param_defaults["regId"] == "12A20000"


def test_grid_south_pole_and_partial_location_mapping() -> None:
    with pytest.raises(ValueError):
        to_grid(-90.0, 126.0)
    with pytest.raises(ValueError):
        normalize_location({"lat": 37.5})
    with pytest.raises(ValueError):
        normalize_location({})


def test_public_all_exports_and_no_duplicates() -> None:
    assert len(kma.__all__) == len(set(kma.__all__))
    assert "PaginationLimitWarning" in kma.__all__
    assert "KmaValidationError" in kma.__all__
    assert issubclass(PaginationLimitWarning, RuntimeWarning)
    assert issubclass(KmaValidationError, kma.KmaError)
