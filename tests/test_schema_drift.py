"""원천 응답 형식 변경(schema drift) 감지 회귀 테스트."""

from __future__ import annotations

import json
import logging
import warnings
from collections.abc import Awaitable, Callable
from datetime import datetime
from pathlib import Path
from typing import Any

import pytest

from kma import DataGoKrClient, KmaClient, KmaSchemaDriftError, KmaSchemaDriftWarning
from kma._schema import ENDPOINT_SCHEMAS, find_missing_fields
from kma.exceptions import KmaParseError
from kma.time_utils import KST

LIVE_SAMPLES = Path(__file__).parent / "data" / "live_samples_2026-12-02.json"
SAMPLES: dict[str, Any] = json.loads(LIVE_SAMPLES.read_text(encoding="utf-8"))["endpoints"]


class _Response:
    status_code = 200
    text = ""

    def __init__(self, payload: dict[str, Any]) -> None:
        self._payload = payload

    def raise_for_status(self) -> None:
        return None

    def json(self) -> dict[str, Any]:
        return self._payload


class _Session:
    def __init__(self, rows: list[dict[str, Any]], *, complete: bool = False) -> None:
        body: dict[str, Any] = {"items": {"item": rows}}
        if complete:
            # 한 페이지에 원천의 모든 행이 들어 있는 완결 응답.
            body.update({"pageNo": 1, "numOfRows": max(1, len(rows)), "totalCount": len(rows)})
        self.payload = {
            "response": {
                "header": {"resultCode": "00", "resultMsg": "NORMAL_SERVICE"},
                "body": body,
            }
        }

    async def get(self, url: str, *, params: dict[str, Any], timeout: float) -> _Response:
        del url, params, timeout
        return _Response(self.payload)


NOW = datetime(2026, 12, 2, 19, 0, tzinfo=KST)

Call = Callable[[KmaClient, DataGoKrClient], Awaitable[Any]]
CALLS: dict[str, Call] = {
    "getUltraSrtNcst": lambda k, d: k.now(nx=60, ny=127),
    "getUltraSrtFcst": lambda k, d: k.forecast.short(nx=60, ny=127),
    "getVilageFcst": lambda k, d: k.forecast.vilage(nx=60, ny=127),
    "MidFcstInfoService/getMidFcst": lambda k, d: d.mid_forecast(stn_id=109),
    "MidFcstInfoService/getMidLandFcst": lambda k, d: d.mid_land_forecast(reg_id="11B00000"),
    "MidFcstInfoService/getMidTa": lambda k, d: d.mid_temperature_forecast(reg_id="11B10101"),
    "MidFcstInfoService/getMidSeaFcst": lambda k, d: d.mid_sea_forecast(reg_id="12A20000"),
    "WthrWrnInfoService/getWthrWrnList": lambda k, d: d.weather_warning_list(
        stn_id=108, from_tm_fc="20261201", to_tm_fc="20261202"
    ),
    "AsosDalyInfoService/getWthrDataList": lambda k, d: d.asos_daily_weather(
        start_dt="20261125", end_dt="20261201"
    ),
    "AsosHourlyInfoService/getWthrDataList": lambda k, d: d.asos_hourly_weather(
        start_dt="20261201", start_hh=1, end_dt="20261201", end_hh=5
    ),
    "BeachInfoservice/getUltraSrtFcstBeach": lambda k, d: d.beach_ultra_short_forecast(
        beach_num=1
    ),
    "BeachInfoservice/getVilageFcstBeach": lambda k, d: d.beach_forecast(beach_num=1),
    "BeachInfoservice/getWhBuoyBeach": lambda k, d: d.beach_wave_height(
        beach_num=1, search_time=NOW
    ),
    "BeachInfoservice/getTideInfoBeach": lambda k, d: d.beach_tide_info(
        beach_num=1, base_date="20261202"
    ),
    "BeachInfoservice/getSunInfoBeach": lambda k, d: d.beach_sun_info(
        beach_num=1, base_date="20261202"
    ),
    "BeachInfoservice/getTwBuoyBeach": lambda k, d: d.beach_water_temperature(
        beach_num=1, search_time=NOW
    ),
}


async def _call(
    endpoint: str, rows: list[dict[str, Any]], *, mode: str = "raise", complete: bool = False
) -> Any:
    session = _Session(rows, complete=complete)
    kma_client = KmaClient("decoded-key", session=session, schema_drift=mode)  # type: ignore[arg-type]
    data_client = DataGoKrClient(
        "decoded-key",
        session=session,
        schema_drift=mode,  # type: ignore[arg-type]
    )
    return await CALLS[endpoint](kma_client, data_client)


def test_every_typed_endpoint_has_a_schema_and_a_live_sample() -> None:
    assert set(CALLS) == set(ENDPOINT_SCHEMAS) == set(SAMPLES)


@pytest.mark.parametrize("endpoint", sorted(SAMPLES))
def test_live_key_sets_match_current_schema(endpoint: str) -> None:
    """2026-12-02 실제 응답 키 집합이 표와 어긋나지 않는다(krex 같은 진행형 사고 탐지)."""

    rows = [dict.fromkeys(SAMPLES[endpoint]["key_counts"], "1")]
    assert find_missing_fields(rows, ENDPOINT_SCHEMAS[endpoint].expected) == ()


@pytest.mark.parametrize("endpoint", sorted(SAMPLES))
async def test_live_sample_rows_parse_without_drift(endpoint: str) -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("error", KmaSchemaDriftWarning)
        result = await _call(endpoint, _live_rows(endpoint), complete=True)
    assert result is not None


def _live_rows(endpoint: str, rename: dict[str, str] | None = None) -> list[dict[str, Any]]:
    """실측 표본 행을 실측 category 코드마다 한 행씩 펼친다(코드 이름은 바꿀 수 있다)."""

    sample = SAMPLES[endpoint]
    codes = sample.get("category_counts")
    if not codes:
        return [dict(sample["sample_row"])]
    rename = rename or {}
    return [{**sample["sample_row"], "category": rename.get(code, code)} for code in codes]


# 2021-06 단기예보 개편의 반대 방향(새 코드 → 옛 코드)으로 이름만 바꾼 표본.
_LEGACY_VILAGE_CODES = {"TMP": "T3H", "PCP": "R06", "SNO": "S06"}


@pytest.mark.parametrize(
    "endpoint", ["getVilageFcst", "BeachInfoservice/getVilageFcstBeach"]
)
async def test_renamed_forecast_codes_warn_on_complete_response(endpoint: str) -> None:
    rows = _live_rows(endpoint, _LEGACY_VILAGE_CODES)
    with pytest.warns(KmaSchemaDriftWarning, match="TMP, PCP, SNO; 처음 보는 코드: R06, S06, T3H"):
        await _call(endpoint, rows, complete=True)


@pytest.mark.parametrize(
    "endpoint",
    [
        "getUltraSrtFcst",
        "getVilageFcst",
        "BeachInfoservice/getUltraSrtFcstBeach",
        "BeachInfoservice/getVilageFcstBeach",
    ],
)
async def test_forecast_with_no_known_category_code_raises(endpoint: str) -> None:
    """코드가 전부 바뀌면(T3H→TMP 같은 개편) 키 검사로는 못 잡으므로 코드로 실패한다."""

    codes = SAMPLES[endpoint]["category_counts"]
    rows = _live_rows(endpoint, {code: f"{code}X" for code in codes})
    with pytest.raises(KmaSchemaDriftError, match="#category"):
        await _call(endpoint, rows, complete=True)


async def test_nowcast_requires_t1h_even_when_other_codes_are_present() -> None:
    rows = [row for row in _live_rows("getUltraSrtNcst") if row["category"] != "T1H"]
    with pytest.raises(KmaSchemaDriftError, match=r"category_codes\(T1H\)"):
        await _call("getUltraSrtNcst", rows, complete=True)


async def test_nowcast_missing_other_code_warns() -> None:
    rows = [row for row in _live_rows("getUltraSrtNcst") if row["category"] != "REH"]
    with pytest.warns(KmaSchemaDriftWarning, match="REH"):
        snapshot = await _call("getUltraSrtNcst", rows, complete=True)
    assert snapshot.humidity is None


async def test_warning_points_at_public_method_caller_for_both_clients() -> None:
    nowcast = [row for row in _live_rows("getUltraSrtNcst") if row["category"] != "REH"]
    beach = _live_rows("BeachInfoservice/getVilageFcstBeach", _LEGACY_VILAGE_CODES)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        session = _Session(nowcast, complete=True)
        await KmaClient("decoded-key", session=session).now(nx=60, ny=127)
        session = _Session(beach, complete=True)
        await DataGoKrClient("decoded-key", session=session).beach_forecast(beach_num=1)
    drift = [w for w in caught if issubclass(w.category, KmaSchemaDriftWarning)]
    assert len(drift) == 2
    assert {Path(w.filename).name for w in drift} == {Path(__file__).name}


async def test_every_drift_is_logged_in_both_modes(caplog: pytest.LogCaptureFixture) -> None:
    row = dict(SAMPLES["BeachInfoservice/getTideInfoBeach"]["sample_row"])
    row["tideLevelNew"] = row.pop("tilevel")
    caplog.set_level(logging.WARNING, logger="kma")
    with pytest.raises(KmaSchemaDriftError):
        await _call("BeachInfoservice/getTideInfoBeach", [row])
    for _ in range(2):
        with pytest.warns(KmaSchemaDriftWarning):
            await _call("BeachInfoservice/getTideInfoBeach", [row], mode="warn")
    records = [r for r in caplog.records if r.name == "kma" and "tilevel" in r.getMessage()]
    assert len(records) == 3
    assert all(str(row["tideLevelNew"]) not in r.getMessage() for r in records)


async def test_renamed_value_key_raises_instead_of_silent_none() -> None:
    """krex 사고 재현: 값 키 이름이 바뀌면 조용히 None이 아니라 실패한다."""

    row = dict(SAMPLES["BeachInfoservice/getTideInfoBeach"]["sample_row"])
    row["tideLevelNew"] = row.pop("tilevel")
    with pytest.raises(KmaSchemaDriftError) as caught:
        await _call("BeachInfoservice/getTideInfoBeach", [row, dict(row)])
    error = caught.value
    assert isinstance(error, KmaParseError)
    assert error.retryable is False
    assert error.failure_kind == "parse"
    assert error.endpoint == "BeachInfoservice/getTideInfoBeach"
    assert error.missing_fields == (("tide_level", ("tilevel",)),)
    assert error.unexpected_keys == ("tideLevelNew",)
    assert str(row["tideLevelNew"]) not in str(error)


async def test_forecast_value_key_rename_raises() -> None:
    row = dict(SAMPLES["getVilageFcst"]["sample_row"])
    row["forecastValue"] = row.pop("fcstValue")
    with pytest.raises(KmaSchemaDriftError, match="fcstValue"):
        await _call("getVilageFcst", [row])


async def test_nowcast_code_change_raises_sparse_partial_passes() -> None:
    base = dict(SAMPLES["getUltraSrtNcst"]["sample_row"])
    sparse = [{**base, "category": "T1H", "obsrValue": "3.2"}]
    snapshot = await _call("getUltraSrtNcst", sparse)
    assert snapshot.temperature == 3.2
    assert snapshot.humidity is None

    renamed = [{**base, "category": "TMP_NOW", "obsrValue": "3.2"}]
    with pytest.raises(KmaSchemaDriftError, match="category"):
        await _call("getUltraSrtNcst", renamed)


async def test_mid_forecast_day_keys_shift_is_not_drift() -> None:
    """중기예보 일차 번호가 발표 시각에 따라 바뀌는 것은 형식 변경이 아니다."""

    rows = await _call(
        "MidFcstInfoService/getMidLandFcst",
        [{"regId": "11B00000", "wf4Am": "맑음", "rnSt4Am": "10"}],
    )
    assert rows[0].reg_id == "11B00000"
    with pytest.raises(KmaSchemaDriftError, match="raw.rnSt"):
        await _call(
            "MidFcstInfoService/getMidLandFcst",
            [{"regId": "11B00000", "wf4Am": "맑음", "rainProb4Am": "10"}],
        )


async def test_empty_value_and_sparse_rows_are_not_drift() -> None:
    row = dict(SAMPLES["BeachInfoservice/getSunInfoBeach"]["sample_row"])
    blank = {**row, "sunrise": "", "sunset": None}
    sparse = {key: value for key, value in row.items() if key != "sunset"}
    rows = await _call("BeachInfoservice/getSunInfoBeach", [blank, sparse])
    assert rows[0].sunrise is None


async def test_warn_mode_returns_rows_and_warns() -> None:
    row = dict(SAMPLES["BeachInfoservice/getWhBuoyBeach"]["sample_row"])
    row.pop("wh")
    with pytest.warns(KmaSchemaDriftWarning, match="getWhBuoyBeach"):
        rows = await _call("BeachInfoservice/getWhBuoyBeach", [row], mode="warn")
    assert rows[0].wave_height is None


def test_invalid_mode_is_rejected() -> None:
    with pytest.raises(ValueError, match="schema_drift"):
        KmaClient("decoded-key", schema_drift="off")  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="schema_drift"):
        DataGoKrClient("decoded-key", schema_drift="off")  # type: ignore[arg-type]
