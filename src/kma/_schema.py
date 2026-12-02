"""원천 응답 형식 변경(schema drift) 감지 표와 검사 헬퍼.

타입 파서 일부는 ``row.get(key)``로 읽고 값이 없으면 ``None``을 넣는다. 원천이
필드 이름을 바꾸면 오류 없이 모든 행이 ``None``이 되므로, endpoint마다 "원천이
보내는 필드 → 파서가 읽는 alias" 표를 두고 응답 단위로 검사한다.

- 값이 빈 것(``""``, null)은 정상 결측이다. 키 자체가 없을 때만 본다.
- 일부 행에서만 없는 것은 희소 필드로 정상이다. 행이 1개 이상인데 모든 행에서
  alias가 하나도 없을 때만 형식 변경으로 본다.
- 알려진 alias 밖의 새 키는 실패 사유가 아니다. 실패할 때 메시지에만 싣는다.

표의 키는 모델 필드 이름이다. ``raw.``로 시작하는 이름은 모델이 ``raw``로만
넘기지만 소비자가 읽는 원천 payload 키 묶음이다(중기예보처럼 발표 시각에 따라
일차 번호가 바뀌는 키는 alias 중 하나만 있으면 된다).

근거: 2026-12-02 live 읽기 전용 응답(tests/data/live_samples_2026-12-02.json).
표의 16개 타입 endpoint 모두 실제 응답 키로 확인했다.
"""

from __future__ import annotations

import logging
import warnings
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from typing import Any, Literal

from .exceptions import KmaSchemaDriftError, KmaSchemaDriftWarning

SchemaDriftMode = Literal["raise", "warn"]
SCHEMA_DRIFT_MODES: tuple[SchemaDriftMode, ...] = ("raise", "warn")

FieldAliases = Mapping[str, tuple[str, ...]]

_MAX_UNEXPECTED_KEYS = 10


@dataclass(frozen=True)
class EndpointSchema:
    """endpoint 하나의 필드 표.

    ``expected``는 원천이 늘 보내는 필드(검사 대상), ``optional``은 원천이 통째로
    안 보낼 수 있거나 파서가 요청값으로 채우는 필드(검사 제외, 알려진 키로만 쓴다).
    """

    expected: FieldAliases
    optional: FieldAliases = field(default_factory=dict)

    def known_keys(self) -> frozenset[str]:
        keys: set[str] = set()
        for aliases in (*self.expected.values(), *self.optional.values()):
            keys.update(aliases)
        return frozenset(keys)


def validate_schema_drift_mode(mode: str) -> SchemaDriftMode:
    if mode == "raise":
        return "raise"
    if mode == "warn":
        return "warn"
    raise ValueError(f"schema_drift must be one of {SCHEMA_DRIFT_MODES}, got {mode!r}")


def find_missing_fields(
    rows: Iterable[Mapping[str, Any]],
    expected: FieldAliases,
) -> tuple[tuple[str, tuple[str, ...]], ...]:
    """모든 행에서 alias 키가 하나도 없는 필드를 반환한다(행이 없으면 빈 tuple)."""

    present: set[str] = set()
    seen_row = False
    for row in rows:
        seen_row = True
        present.update(str(key) for key in row)
    if not seen_row:
        return ()
    return tuple(
        (name, aliases)
        for name, aliases in expected.items()
        if not any(alias in present for alias in aliases)
    )


#: 형식 변경은 ``warnings``(기본 필터는 같은 위치 경고를 한 번만 보여 준다)와 별도로
#: 이 logger에 매번 남긴다. 장기 수집기는 이 logger를 수집하면 된다.
logger = logging.getLogger("kma")

#: ``warnings.warn``이 가리킬 frame. 헬퍼(1) → 검사 함수(2) → 클라이언트
#: ``_check_drift``(3) → 공개 메서드(4) → 그 메서드를 부른 곳(5). ``KmaClient``와
#: ``DataGoKrClient`` 모두 ``_check_drift``를 거쳐 같은 깊이를 쓴다.
WARN_STACKLEVEL = 5


def _emit_warning(message: str) -> None:
    logger.warning(message)
    warnings.warn(message, KmaSchemaDriftWarning, stacklevel=WARN_STACKLEVEL)


def report_schema_drift(
    endpoint: str,
    missing: tuple[tuple[str, tuple[str, ...]], ...],
    unexpected: Iterable[str],
    *,
    mode: SchemaDriftMode,
) -> None:
    """형식 변경을 logger에 남기고, 모드에 따라 예외 또는 경고를 낸다(값은 싣지 않는다)."""

    error = KmaSchemaDriftError(endpoint, missing, tuple(sorted(unexpected))[:_MAX_UNEXPECTED_KEYS])
    if mode == "warn":
        _emit_warning(str(error))
        return
    logger.warning(str(error))
    raise error


def check_schema_drift(
    rows: list[Mapping[str, Any]],
    endpoint: str,
    *,
    mode: SchemaDriftMode = "raise",
    schema: EndpointSchema | None = None,
) -> None:
    """응답 행 묶음에서 형식 변경을 찾으면 예외(기본) 또는 경고를 낸다."""

    resolved = schema if schema is not None else ENDPOINT_SCHEMAS[endpoint]
    missing = find_missing_fields(rows, resolved.expected)
    if not missing:
        return
    unexpected = {str(key) for row in rows for key in row} - resolved.known_keys()
    report_schema_drift(endpoint, missing, unexpected, mode=mode)


@dataclass(frozen=True)
class CategorySchema:
    """category 코드를 값으로 싣는 endpoint의 코드 표.

    코드가 키 대신 값으로 오므로 키 검사만으로는 2021년 같은 코드 개편(T3H→TMP,
    R06→PCP)을 못 잡는다. ``required``가 하나라도 없거나, 읽는 코드(``expected`` +
    ``optional``)가 하나도 없으면 실패한다. 완결 응답(모든 행을 받음)에서 ``expected``
    중 빠진 코드가 있으면 경고한다.
    """

    expected: tuple[str, ...]
    optional: tuple[str, ...] = ()
    required: tuple[str, ...] = ()

    def known(self) -> frozenset[str]:
        return frozenset((*self.expected, *self.optional, *self.required))


def check_categories(
    rows: list[Mapping[str, Any]],
    endpoint: str,
    schema: CategorySchema,
    *,
    complete: bool,
    mode: SchemaDriftMode = "raise",
) -> None:
    """category 코드 집합으로 코드 체계 변경을 찾는다(행이 없으면 보지 않는다)."""

    if not rows:
        return
    present = {str(row.get("category")) for row in rows if row.get("category") is not None}
    label = f"{endpoint}#category"
    unexpected = present - schema.known()
    missing_required = tuple(code for code in schema.required if code not in present)
    if missing_required or not present & schema.known():
        codes = missing_required or tuple(sorted(schema.known()))
        report_schema_drift(label, (("category_codes", codes),), unexpected, mode=mode)
        return
    missing_expected = tuple(code for code in schema.expected if code not in present)
    if complete and missing_expected:
        message = (
            f"KMA {label} 완결 응답에 없는 category 코드: {', '.join(missing_expected)}"
            + (f"; 처음 보는 코드: {', '.join(sorted(unexpected))}" if unexpected else "")
        )
        _emit_warning(message)


# 초단기실황은 8개 category를 늘 보낸다(관측 결측도 행은 오고 값이 -998.9 등이다).
# 기온 T1H는 now()의 핵심이라 단독으로도 필수다.
NCST_CATEGORIES = CategorySchema(
    expected=("T1H", "RN1", "UUU", "VVV", "REH", "PTY", "VEC", "WSD"),
    required=("T1H",),
)
# 초단기예보(격자·해수욕장): 2026-12-02 실측 10개 + POP(실측에 새로 보임, 문서 밖).
ULTRA_SRT_FCST_CATEGORIES = CategorySchema(
    expected=("T1H", "RN1", "SKY", "UUU", "VVV", "REH", "PTY", "LGT", "VEC", "WSD"),
    optional=("POP",),
)
# 단기예보(격자·해수욕장): 2026-12-02 실측 12개. 최저·최고기온(TMN·TMX)은 발표 시각과
# 예보일에 따라 빠질 수 있어 경고 대상에서 뺀다.
VILAGE_FCST_CATEGORIES = CategorySchema(
    expected=(
        "TMP", "UUU", "VVV", "VEC", "WSD", "SKY", "PTY", "POP", "WAV", "PCP", "REH", "SNO",
    ),
    optional=("TMN", "TMX"),
)
CATEGORY_SCHEMAS: dict[str, CategorySchema] = {
    "getUltraSrtNcst": NCST_CATEGORIES,
    "getUltraSrtFcst": ULTRA_SRT_FCST_CATEGORIES,
    "getVilageFcst": VILAGE_FCST_CATEGORIES,
    "BeachInfoservice/getUltraSrtFcstBeach": ULTRA_SRT_FCST_CATEGORIES,
    "BeachInfoservice/getVilageFcstBeach": VILAGE_FCST_CATEGORIES,
}


def _days(prefix: str, suffixes: Iterable[str]) -> tuple[str, ...]:
    return tuple(f"{prefix}{suffix}" for suffix in suffixes)


# 중기예보는 발표 시각에 따라 D+3/4/5부터 D+10까지 온다. 오전·오후가 나뉘는 날은
# Am/Pm 접미사가 붙는다(2026-11-27부터 18시 1회 발표: D+5~10).
_MID_AM_PM_DAYS = ("3Am", "3Pm", "4Am", "4Pm", "5Am", "5Pm", "6Am", "6Pm", "7Am", "7Pm")
_MID_LATE_DAYS = ("8", "9", "10")
_MID_ALL_DAYS = tuple(str(day) for day in range(3, 11))

_GRID_FORECAST: FieldAliases = {
    # category·nx·ny·baseDate·baseTime·fcstDate·fcstTime은 파서가 ``row[...]``로
    # 읽어 없으면 이미 KmaParseError다. 값 필드만 ``.get``이라 여기서 본다.
    "value": ("fcstValue",),
}
_GRID_FORECAST_REQUIRED: FieldAliases = {
    "category": ("category",),
    "base_at": ("baseDate", "baseTime"),
    "forecast_at": ("fcstDate", "fcstTime"),
    "nx": ("nx",),
    "ny": ("ny",),
}

ENDPOINT_SCHEMAS: dict[str, EndpointSchema] = {
    # 초단기실황: 값은 category별 obsrValue다. 기준 시각·격자는 요청값으로 채운다.
    "getUltraSrtNcst": EndpointSchema(
        expected={"category": ("category",), "obsr_value": ("obsrValue",)},
        optional={
            "base_at": ("baseDate", "baseTime"),
            "nx": ("nx",),
            "ny": ("ny",),
        },
    ),
    "getUltraSrtFcst": EndpointSchema(_GRID_FORECAST, _GRID_FORECAST_REQUIRED),
    "getVilageFcst": EndpointSchema(_GRID_FORECAST, _GRID_FORECAST_REQUIRED),
    "BeachInfoservice/getUltraSrtFcstBeach": EndpointSchema(
        {**_GRID_FORECAST, "nx": ("nx",), "ny": ("ny",)},
        {**_GRID_FORECAST_REQUIRED, "beach_num": ("beachNum",)},
    ),
    "BeachInfoservice/getVilageFcstBeach": EndpointSchema(
        {**_GRID_FORECAST, "nx": ("nx",), "ny": ("ny",)},
        {**_GRID_FORECAST_REQUIRED, "beach_num": ("beachNum",)},
    ),
    "BeachInfoservice/getWhBuoyBeach": EndpointSchema(
        expected={"wave_height": ("wh",)},
        optional={"observed_at": ("tm",), "beach_num": ("beachNum",)},
    ),
    "BeachInfoservice/getTwBuoyBeach": EndpointSchema(
        expected={"water_temperature": ("tw",)},
        optional={"observed_at": ("tm",), "beach_num": ("beachNum",)},
    ),
    "BeachInfoservice/getTideInfoBeach": EndpointSchema(
        expected={
            "station_name": ("tiStnld",),
            "tide_time": ("tiTime",),
            "tide_type": ("tiType",),
            "tide_level": ("tilevel",),
        },
        optional={"base_date": ("baseDate",), "beach_num": ("beachNum",)},
    ),
    "BeachInfoservice/getSunInfoBeach": EndpointSchema(
        expected={"sunrise": ("sunrise",), "sunset": ("sunset",)},
        optional={"base_date": ("baseDate",), "beach_num": ("beachNum",)},
    ),
    # 중기전망: 실서버는 wfSv 하나만 보낸다. tmFc·stnId는 에코하지 않는다.
    "MidFcstInfoService/getMidFcst": EndpointSchema(
        expected={"raw.wfSv": ("wfSv",)},
        optional={"tm_fc": ("tmFc",), "stn_id": ("stnId",)},
    ),
    "MidFcstInfoService/getMidLandFcst": EndpointSchema(
        expected={
            "reg_id": ("regId",),
            "raw.wf": _days("wf", _MID_AM_PM_DAYS + _MID_LATE_DAYS),
            "raw.rnSt": _days("rnSt", _MID_AM_PM_DAYS + _MID_LATE_DAYS),
        },
        optional={"tm_fc": ("tmFc",)},
    ),
    "MidFcstInfoService/getMidTa": EndpointSchema(
        expected={
            "reg_id": ("regId",),
            "raw.taMin": _days("taMin", _MID_ALL_DAYS),
            "raw.taMax": _days("taMax", _MID_ALL_DAYS),
        },
        optional={
            "tm_fc": ("tmFc",),
            # 범위 키(taMin5Low/High 등)는 소비자 정규화 대상이 아니다.
            "raw.range": tuple(
                f"{kind}{day}{bound}"
                for kind in ("taMin", "taMax")
                for day in _MID_ALL_DAYS
                for bound in ("Low", "High")
            ),
        },
    ),
    "MidFcstInfoService/getMidSeaFcst": EndpointSchema(
        expected={
            "reg_id": ("regId",),
            "raw.wf": _days("wf", _MID_AM_PM_DAYS + _MID_LATE_DAYS),
            "raw.wh": tuple(
                f"wh{day}{band}{half}"
                for day in range(3, 11)
                for band in ("A", "B")
                for half in (("Am", "Pm") if day <= 7 else ("",))
            ),
        },
        optional={"tm_fc": ("tmFc",)},
    ),
    "WthrWrnInfoService/getWthrWrnList": EndpointSchema(
        expected={
            "stn_id": ("stnId",),
            "tm_fc": ("tmFc",),
            "seq": ("tmSeq",),
            "title": ("title",),
        },
    ),
    # ASOS는 수십 개 열을 보낸다. 모델이 타입화한 열만 검사하고 나머지는 새 키로 본다.
    "AsosDalyInfoService/getWthrDataList": EndpointSchema(
        expected={
            "stn_id": ("stnId",),
            "stn_name": ("stnNm",),
            "date": ("tm",),
            "avg_temperature": ("avgTa",),
            "min_temperature": ("minTa",),
            "max_temperature": ("maxTa",),
            "precipitation": ("sumRn",),
            "avg_wind_speed": ("avgWs",),
            "avg_humidity": ("avgRhm",),
        },
    ),
    "AsosHourlyInfoService/getWthrDataList": EndpointSchema(
        expected={
            "stn_id": ("stnId",),
            "stn_name": ("stnNm",),
            "observed_at": ("tm",),
            "temperature": ("ta",),
            "precipitation": ("rn",),
            "wind_speed": ("ws",),
            "wind_direction": ("wd",),
            "humidity": ("hm",),
            "pressure": ("pa",),
            "sea_level_pressure": ("ps",),
        },
    ),
}
