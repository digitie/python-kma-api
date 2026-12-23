from datetime import UTC, date, datetime

from kma.time_utils import (
    KST,
    as_kst,
    base_available_at,
    cache_expire_at,
    latest_mid_fcst_base,
    latest_mid_fcst_time,
    latest_ultra_srt_fcst_base,
    latest_ultra_srt_ncst_base,
    latest_vilage_base,
    mid_fcst_publish_hours,
    parse_kma_datetime,
)


def test_latest_ultra_srt_ncst_base_waits_until_15_minutes() -> None:
    assert latest_ultra_srt_ncst_base(datetime(2026, 4, 30, 14, 14, 59, tzinfo=KST)) == (
        "20260430",
        "1300",
    )
    assert latest_ultra_srt_ncst_base(datetime(2026, 4, 30, 14, 15, tzinfo=KST)) == (
        "20260430",
        "1400",
    )
    # 자정 직후에는 전날 마지막 시각을 고른다.
    assert latest_ultra_srt_ncst_base(datetime(2026, 5, 1, 0, 14, tzinfo=KST)) == (
        "20260430",
        "2300",
    )
    assert latest_ultra_srt_ncst_base(datetime(2026, 5, 1, 0, 15, tzinfo=KST)) == (
        "20260501",
        "0000",
    )


def test_ultra_srt_ncst_availability_and_cache_follow_the_15_minute_delay() -> None:
    assert base_available_at("getUltraSrtNcst", "20260430", "1400").isoformat() == (
        "2026-04-30T14:15:00+09:00"
    )
    assert cache_expire_at("getUltraSrtNcst", "20260430", "1400").isoformat() == (
        "2026-04-30T15:15:00+09:00"
    )


def test_latest_ultra_srt_fcst_base_waits_until_45_minutes() -> None:
    assert latest_ultra_srt_fcst_base(datetime(2026, 4, 30, 14, 44, tzinfo=KST)) == (
        "20260430",
        "1330",
    )
    assert latest_ultra_srt_fcst_base(datetime(2026, 4, 30, 14, 50, tzinfo=KST)) == (
        "20260430",
        "1430",
    )


def test_latest_vilage_base_uses_previous_day_before_first_release() -> None:
    assert latest_vilage_base(datetime(2026, 4, 30, 2, 5, tzinfo=KST)) == (
        "20260429",
        "2300",
    )
    assert latest_vilage_base(datetime(2026, 4, 30, 2, 15, tzinfo=KST)) == (
        "20260430",
        "0200",
    )


def test_latest_mid_fcst_base_waits_until_release_delay() -> None:
    assert latest_mid_fcst_base(datetime(2026, 5, 1, 6, 5, tzinfo=KST)) == (
        "20260430",
        "1800",
    )
    assert latest_mid_fcst_base(datetime(2026, 5, 1, 6, 15, tzinfo=KST)) == (
        "20260501",
        "0600",
    )
    assert latest_mid_fcst_time(datetime(2026, 5, 1, 18, 15, tzinfo=KST)) == "202605011800"


def test_mid_fcst_is_issued_once_at_18_from_2026_11_27() -> None:
    # data.go.kr 「기상청_중기예보 조회서비스」: "2026.11.26. 이후 18시 1회 발표". 11-26 06시가
    # 마지막 06시 발표이고 11-27부터 tmFc=…0600은 빈 결과다.
    assert mid_fcst_publish_hours(date(2026, 11, 26)) == (6, 18)
    assert mid_fcst_publish_hours(date(2026, 11, 27)) == (18,)
    assert latest_mid_fcst_time(datetime(2026, 11, 26, 6, 15, tzinfo=KST)) == "202611260600"
    assert latest_mid_fcst_time(datetime(2026, 11, 26, 18, 15, tzinfo=KST)) == "202611261800"
    # 11-27 낮에는 06시 발표가 없으므로 전날 18시를 고른다.
    assert latest_mid_fcst_time(datetime(2026, 11, 27, 6, 15, tzinfo=KST)) == "202611261800"
    assert latest_mid_fcst_time(datetime(2026, 11, 30, 18, 5, tzinfo=KST)) == "202611291800"
    assert latest_mid_fcst_time(datetime(2026, 11, 30, 18, 10, tzinfo=KST)) == "202611301800"
    assert latest_mid_fcst_base(datetime(2026, 12, 1, 0, 5, tzinfo=KST)) == ("20261130", "1800")


def test_mid_fcst_cache_expires_at_the_next_issuance_on_either_schedule() -> None:
    assert cache_expire_at("getMidLandFcst", "20261126", "0600").isoformat() == (
        "2026-11-26T18:10:00+09:00"
    )
    # 11-26 18시 다음은 11-27 06시가 아니라 11-27 18시다.
    assert cache_expire_at("getMidTa", "20261126", "1800").isoformat() == (
        "2026-11-27T18:10:00+09:00"
    )
    assert cache_expire_at("getMidFcst", "20261129", "1800").isoformat() == (
        "2026-11-30T18:10:00+09:00"
    )


def test_base_available_at_and_cache_expire_at_follow_endpoint_schedule() -> None:
    assert base_available_at("getVilageFcst", "20260430", "1100").isoformat() == (
        "2026-04-30T11:10:00+09:00"
    )
    assert cache_expire_at("getVilageFcst", "20260430", "1100").isoformat() == (
        "2026-04-30T14:10:00+09:00"
    )
    assert cache_expire_at("getVilageFcst", "20260430", "2300").isoformat() == (
        "2026-05-01T02:10:00+09:00"
    )
    assert cache_expire_at("getUltraSrtFcst", "20260430", "1430").isoformat() == (
        "2026-04-30T15:45:00+09:00"
    )
    assert cache_expire_at("getMidLandFcst", "20260501", "0600").isoformat() == (
        "2026-05-01T18:10:00+09:00"
    )


def test_naive_datetime_is_interpreted_as_kst() -> None:
    assert as_kst(datetime(2026, 4, 30, 14, 0)).tzinfo == KST
    assert latest_ultra_srt_ncst_base(datetime(2026, 4, 30, 14, 45)) == (
        "20260430",
        "1400",
    )


def test_aware_datetime_is_converted_to_kst() -> None:
    assert latest_ultra_srt_ncst_base(datetime(2026, 4, 30, 5, 45, tzinfo=UTC)) == (
        "20260430",
        "1400",
    )


def test_parse_kma_datetime_returns_kst_aware_datetime() -> None:
    parsed = parse_kma_datetime("20260430", "1430")
    assert parsed.isoformat() == "2026-04-30T14:30:00+09:00"
