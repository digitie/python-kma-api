"""기상청 category와 code 매핑."""

from __future__ import annotations

import math
import re

from .enums import KmaEndpoint, WeatherCategory, enum_value
from .missing import is_missing

SKY_LABELS = {
    "1": "맑음",
    "3": "구름많음",
    "4": "흐림",
}

PTY_NCST_LABELS = {
    "0": "없음",
    "1": "비",
    "2": "비/눈",
    "3": "눈",
    "5": "빗방울",
    "6": "빗방울눈날림",
    "7": "눈날림",
}

PTY_FCST_LABELS = {
    "0": "없음",
    "1": "비",
    "2": "비/눈",
    "3": "눈",
    "4": "소나기",
}

CATEGORY_UNITS = {
    "T1H": "C",
    "TMP": "C",
    "TMN": "C",
    "TMX": "C",
    "RN1": "mm",
    "PCP": "mm",
    "SNO": "cm",
    "REH": "%",
    "UUU": "m/s",
    "VVV": "m/s",
    "VEC": "deg",
    "WSD": "m/s",
    "POP": "%",
    "WAV": "m",
}

_NUMERIC_CATEGORIES = {
    "T1H",
    "TMP",
    "TMN",
    "TMX",
    "RN1",
    "REH",
    "UUU",
    "VVV",
    "VEC",
    "WSD",
    "POP",
    "WAV",
}


def label_for(
    category: str | WeatherCategory,
    value: object,
    *,
    endpoint: str | KmaEndpoint = "",
) -> str | None:
    category_code = enum_value(category)
    code = enum_value(value)
    endpoint_code = enum_value(endpoint) if endpoint else ""
    if category_code == WeatherCategory.SKY.value:
        return SKY_LABELS.get(code)
    if category_code == WeatherCategory.PRECIPITATION_TYPE.value:
        if endpoint_code == KmaEndpoint.ULTRA_SRT_NCST.value:
            return PTY_NCST_LABELS.get(code)
        return PTY_FCST_LABELS.get(code)
    return None


def normalize_value(category: str | WeatherCategory, value: object) -> str | float | None:
    """단기예보 ``fcstValue``를 category에 맞게 정규화합니다.

    값이 없거나(빈 문자열·공백) 활용가이드 Missing 센티널(``abs(v) >= 900``)이면
    category와 무관하게 ``None``을 반환합니다. 원문은 호출자가 ``raw``에 보존합니다.
    """

    category_code = enum_value(category)
    raw = "" if value is None else str(value).strip()
    if is_missing(raw):
        return None
    if category_code in {WeatherCategory.PRECIPITATION.value, WeatherCategory.SNOW.value}:
        return raw
    if category_code in _NUMERIC_CATEGORIES:
        try:
            number = float(raw)
        except ValueError:
            return raw
        if not math.isfinite(number):
            return None
        return number
    return raw


def unit_for(category: str | WeatherCategory) -> str | None:
    """알려진 기상청 category의 관례적 단위를 반환합니다."""

    return CATEGORY_UNITS.get(enum_value(category))


def is_numeric_category(category: str | WeatherCategory) -> bool:
    """`kma`가 해당 category 값을 보통 float로 변환하는지 반환합니다."""

    return enum_value(category) in _NUMERIC_CATEGORIES


def parse_amount(value: object) -> float | None:
    """기상청 강수량/적설량 라벨을 대표 float 값으로 파싱합니다.

    범위 라벨은 중간값으로, 열린 범위 라벨은 경계값으로 표현합니다.
    알 수 없는 비어 있지 않은 값은 예외 대신 `None`을 반환합니다.
    """

    if value is None:
        return None
    text = str(value).strip()
    if not text or text in {"강수없음", "적설없음", "없음", "0", "0.0"}:
        return 0.0

    number_pattern = r"[-+]?\d+(?:\.\d+)?"
    numbers = [float(match) for match in re.findall(number_pattern, text)]
    if not numbers:
        return None
    if "미만" in text or "<" in text:
        return numbers[0] / 2.0
    if "~" in text and len(numbers) >= 2:
        return (numbers[0] + numbers[1]) / 2.0
    return numbers[0]
