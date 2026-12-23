"""기상청 endpoint용 KST 기준 base date/time 계산."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date, datetime, timedelta, timezone

from .enums import KmaEndpoint, enum_value

KST = timezone(timedelta(hours=9))
VILAGE_PUBLISH_HOURS = (2, 5, 8, 11, 14, 17, 20, 23)
#: 중기예보 정기 발표 시각. data.go.kr 「기상청_중기예보 조회서비스」는 "2026.11.26. 이후 18시 1회
#: 발표"로 바뀌었다(그 전에는 06·18시 2회). 2026-11-26 06시 발표가 마지막 06시 발표이고,
#: 2026-11-27부터 `tmFc=…0600`은 빈 결과다.
MID_FCST_PUBLISH_HOURS = (18,)
#: 2026-11-26까지의 발표 시각(06·18시 2회).
MID_FCST_LEGACY_PUBLISH_HOURS = (6, 18)
#: 18시 1회 발표만 있는 첫 날짜(KST).
MID_FCST_SINGLE_ISSUE_SINCE = date(2026, 11, 27)
# 제공처 가이드는 10분 뒤부터 제공한다고 적는다. 5분을 더 둔다. 늦게 올라온 시각은 빈 결과로
# 오고 ``KmaClient.now()``는 직전 시각으로 물러나지 않는다(호출자가 ``when``으로 정한다).
ULTRA_SRT_NCST_DELAY = timedelta(minutes=15)
ULTRA_SRT_FCST_DELAY = timedelta(minutes=15)
VILAGE_FCST_DELAY = timedelta(minutes=10)
MID_FCST_DELAY = timedelta(minutes=10)

_MID_FCST_OPERATIONS = {
    "MidFcstInfoService",
    "getMidFcst",
    "getMidLandFcst",
    "getMidTa",
    "getMidSeaFcst",
}


def as_kst(when: datetime | None = None) -> datetime:
    """한국표준시 timezone-aware `datetime`을 반환합니다."""

    if when is None:
        return datetime.now(KST)
    if when.tzinfo is None:
        return when.replace(tzinfo=KST)
    return when.astimezone(KST)


def format_base(base_at: datetime) -> tuple[str, str]:
    base_at = as_kst(base_at)
    return base_at.strftime("%Y%m%d"), base_at.strftime("%H%M")


def latest_ultra_srt_ncst_base(when: datetime | None = None) -> tuple[str, str]:
    """`getUltraSrtNcst`에서 사용할 수 있는 최신 base를 반환합니다.

    관측값은 매시 `HH:00`에 발표되고 보통 `HH:40` 이후 조회 가능합니다.
    """

    cutoff = as_kst(when) - ULTRA_SRT_NCST_DELAY
    base_at = cutoff.replace(minute=0, second=0, microsecond=0)
    return format_base(base_at)


def latest_ultra_srt_fcst_base(when: datetime | None = None) -> tuple[str, str]:
    """`getUltraSrtFcst`에서 사용할 수 있는 최신 base를 반환합니다.

    예보는 매시 `HH:30`에 발표되고 보통 `HH:45` 이후 조회 가능합니다.
    """

    cutoff = as_kst(when) - ULTRA_SRT_FCST_DELAY
    if cutoff.minute >= 30:
        base_at = cutoff.replace(minute=30, second=0, microsecond=0)
    else:
        base_at = (cutoff - timedelta(hours=1)).replace(minute=30, second=0, microsecond=0)
    return format_base(base_at)


def latest_vilage_base(when: datetime | None = None) -> tuple[str, str]:
    """`getVilageFcst`에서 사용할 수 있는 최신 base를 반환합니다."""

    return _latest_base_for_hours(when, VILAGE_PUBLISH_HOURS, delay=VILAGE_FCST_DELAY)


def mid_fcst_publish_hours(day: date) -> tuple[int, ...]:
    """그 날짜(KST)의 중기예보 정기 발표 시각을 반환합니다.

    2026-11-26까지는 06·18시, 2026-11-27부터는 18시뿐입니다(`MID_FCST_SINGLE_ISSUE_SINCE`).
    """

    if day >= MID_FCST_SINGLE_ISSUE_SINCE:
        return MID_FCST_PUBLISH_HOURS
    return MID_FCST_LEGACY_PUBLISH_HOURS


def latest_mid_fcst_base(when: datetime | None = None) -> tuple[str, str]:
    """중기예보 `tmFc`에 사용할 수 있는 최신 발표 기준시각을 반환합니다.

    발표 시각은 날짜마다 `mid_fcst_publish_hours()`를 따릅니다. 2026-11-27 이후 18시 10분 전이면
    전날 18시 발표를 고릅니다.
    """

    cutoff = as_kst(when) - MID_FCST_DELAY
    day = cutoff.date()
    for _ in range(2):
        usable = [
            candidate
            for candidate in (
                datetime(day.year, day.month, day.day, hour, tzinfo=KST)
                for hour in mid_fcst_publish_hours(day)
            )
            if candidate <= cutoff
        ]
        if usable:
            return format_base(max(usable))
        day -= timedelta(days=1)
    raise AssertionError("중기예보 발표 시각은 매일 하나 이상이다")


def latest_mid_fcst_time(when: datetime | None = None) -> str:
    """중기예보 `tmFc` 파라미터용 `YYYYMMDDHHMM` 문자열을 반환합니다."""

    base_date, base_time = latest_mid_fcst_base(when)
    return f"{base_date}{base_time}"


def base_available_at(
    endpoint: str | KmaEndpoint,
    base_date: str,
    base_time: str,
) -> datetime:
    """해당 endpoint의 base data가 조회 가능해지는 KST 시각을 반환합니다."""

    return parse_kma_datetime(base_date, base_time) + _availability_delay(endpoint)


def cache_expire_at(
    endpoint: str | KmaEndpoint,
    base_date: str,
    base_time: str,
) -> datetime:
    """base data cache를 자연 만료시키기 좋은 다음 발표 조회 가능 시각을 반환합니다."""

    base_at = parse_kma_datetime(base_date, base_time)
    next_base = _next_publish_at(endpoint, base_at)
    return next_base + _availability_delay(endpoint)


def parse_kma_datetime(date_value: str, time_value: str) -> datetime:
    """기상청 `YYYYMMDD`와 `HHMM` 필드를 KST aware `datetime`으로 파싱합니다."""

    return datetime.strptime(f"{date_value}{time_value}", "%Y%m%d%H%M").replace(tzinfo=KST)


def _latest_base_for_hours(
    when: datetime | None,
    publish_hours: Sequence[int],
    *,
    delay: timedelta,
) -> tuple[str, str]:
    cutoff = as_kst(when) - delay
    candidates = [
        cutoff.replace(hour=hour, minute=0, second=0, microsecond=0)
        for hour in publish_hours
    ]
    usable = [candidate for candidate in candidates if candidate <= cutoff]
    if usable:
        return format_base(max(usable))

    previous = (cutoff - timedelta(days=1)).replace(
        hour=max(publish_hours),
        minute=0,
        second=0,
        microsecond=0,
    )
    return format_base(previous)


def _availability_delay(endpoint: str | KmaEndpoint) -> timedelta:
    endpoint_code = enum_value(endpoint)
    if endpoint_code == KmaEndpoint.ULTRA_SRT_NCST.value:
        return ULTRA_SRT_NCST_DELAY
    if endpoint_code == KmaEndpoint.ULTRA_SRT_FCST.value:
        return ULTRA_SRT_FCST_DELAY
    if endpoint_code == KmaEndpoint.VILAGE_FCST.value:
        return VILAGE_FCST_DELAY
    if endpoint_code in _MID_FCST_OPERATIONS:
        return MID_FCST_DELAY
    raise ValueError(f"unsupported endpoint schedule: {endpoint_code}")


def _next_publish_at(endpoint: str | KmaEndpoint, base_at: datetime) -> datetime:
    endpoint_code = enum_value(endpoint)
    base_at = as_kst(base_at).replace(second=0, microsecond=0)
    if endpoint_code == KmaEndpoint.ULTRA_SRT_NCST.value:
        return _next_hourly_publish_at(base_at, minute=0)
    if endpoint_code == KmaEndpoint.ULTRA_SRT_FCST.value:
        return _next_hourly_publish_at(base_at, minute=30)
    if endpoint_code == KmaEndpoint.VILAGE_FCST.value:
        return _next_publish_from_hours(base_at, VILAGE_PUBLISH_HOURS)
    if endpoint_code in _MID_FCST_OPERATIONS:
        return _next_mid_publish_at(base_at)
    raise ValueError(f"unsupported endpoint schedule: {endpoint_code}")


def _next_mid_publish_at(base_at: datetime) -> datetime:
    day = base_at.date()
    for _ in range(2):
        for hour in mid_fcst_publish_hours(day):
            candidate = datetime(day.year, day.month, day.day, hour, tzinfo=KST)
            if candidate > base_at:
                return candidate
        day += timedelta(days=1)
    raise AssertionError("중기예보 발표 시각은 매일 하나 이상이다")


def _next_hourly_publish_at(base_at: datetime, *, minute: int) -> datetime:
    candidate = base_at.replace(minute=minute)
    if candidate <= base_at:
        return candidate + timedelta(hours=1)
    return candidate


def _next_publish_from_hours(base_at: datetime, publish_hours: Sequence[int]) -> datetime:
    for hour in publish_hours:
        candidate = base_at.replace(hour=hour, minute=0)
        if candidate > base_at:
            return candidate
    return (base_at + timedelta(days=1)).replace(hour=publish_hours[0], minute=0)
