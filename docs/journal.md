# JOURNAL — 작업 일지

## 2026-12-23 — 초단기실황 대기 40분 → 15분

- 소유자 승인. 제공처 가이드는 10분 뒤 제공으로 적고, 2026-12-23 16시 자료는 표본 격자 모두 16:12에 조회됐다. 한 시각만 본 결과라 가이드보다 5분을 더 두었다.
- 이 라이브러리를 쓰는 앱은 weather 하나라 기본값을 바꿨다. 시각은 이미 `when`으로 정할 수 있어 새 설정을 더하지 않았다.
- `now()`에 직전 시각으로 물러나는 동작이 없음을 시험으로 고정했다. 물러날지와 추가 호출 한도는 여러 격자를 도는 앱이 정한다.
- 실제 API는 부르지 않았다.

## 2026-12-22 — Python 3.12 통일

- 소유자 결정으로 모든 저장소의 Python 기준을 3.12로 맞췄다. `requires-python`, ruff·mypy 기준, CI를 바꾸고 여러 버전 반복을 없앴다.
- 새 ruff 기준이 요구한 제네릭 표기만 고쳤다. 공개 API와 동작은 그대로다. 다음 단계는 3.14 이전이다.

## 2026-11-15 — 초당 제한 23의 공통 HTTP 재시도 복구

- 공식 초당 제한 23이 일반 요청 오류·비재시도로 떨어지던 분류를 `rate_limit`·`retryable=True`로 수정했다. JSON/XML의 작은 표준 오류만 기존 단일 HTTP 루프의 토큰·최대 시도·백오프·`Retry-After`에 연결했다. 최종 오류 해석과 인증값 제거는 기존 클라이언트 경계를 유지한다.
- 일일 quota22·인증·NO_DATA03·알 수 없는 오류는 기존 단일 시도/빈 성공 계약을 유지했다. 정상 header00+기온23은 JSON 해석 1회이고 대형 정상 본문은 추가 JSON/XML 해석 0회다. 새 설정·중첩 재시도·provider 호출은 추가하지 않았다.
- 새 회귀 43개 중 수정 전 13개가 실제 실패했다. 수정 후 집중 WSL 128개, 전체 오프라인 WSL 및 네트워크 차단 Docker 각각 306개·14 subtests 통과/12 integration 제외를 확인했다. 환경 간 및 집중/전체 수는 합산하지 않는다.
- 다음 작업은 SDK 변경의 상위 PR/CI 정산과 소비자 고정 SHA 반영이다. 이 작업에서는 설치·운영 배포·커밋·푸시·실 API 부하 검증을 하지 않았다.

## 2026-10-23 — typed 페이지 완결 receipt (구현·검증 중)

- Weather 성공 export가 부분 KMA 응답을 전체 집합으로 오인하지 않도록 `ResponseMetadata.pagination`과 공개 frozen `PaginationReceipt`를 추가한다. typed now/forecast는 페이지 echo·고정 totalCount/numOfRows·페이지별/누적 실제 행 수를 검증한다. 불일치는 typed KmaParseError이며 metadata 생략 레거시는 값을 유지하되 complete=False다.
- 첫 NO_DATA03은 기존 정상 빈 결과를 유지하며 now snapshot에는 명시0 receipt가 남는다. 중간 페이지03은 부분 성공으로 반환하지 않는다. 빈 예보 list에는 item metadata가 없으므로 그것만으로 정상0 완결을 승인하지 않는다.
- pagination complete는 원천 페이지/행 수 증거이며 항목 의미·유일성·발표 revision·downstream 전체 scope 권위를 대신하지 않는다. Weather의 collector/3B/실제API 배선·운영 적용은 별도다.
- Windows Python3.10 집중38 PASS·전체263 PASS/12 live deselected/14 subtests, Ruff·mypy26개파일 PASS. CI·2리뷰·live는 진행 중이다. 기존 로컬 .venv에 pytest-asyncio가 없어 거절된 환경 실패를 별도 전용 dev venv로 해소했고 기존 .venv/미커밋 .gitignore/.claude는 변경하지 않았다.

## 2026-09-14 — 비동기 전용 API와 공통 TPS

- 원격 최신 main 기준으로 Kma/DataGoKr/ApiHub와 생성 endpoint 470개를 비동기로 통합했다.
- 공통 버킷으로 첫 송신·재시도·redirect·탐색·디버그·페이지를 제한하고 취소/종료를 검증했다.
- CLI/UI와 실제 생성기의 예제를 갱신했다. 검증 및 두 리뷰 결과는 verification-async-tps.md에 기록한다.


새 항목은 항상 파일 맨 위에 추가(역시간순). 기존 항목은 절대 수정하지 않는다 — 잘못된 결정조차 기록으로 남는 것이 가치다.

## 2026-09-11 (claude, asyncio 재검증 2인 적대적 리뷰 — ApiHubClient.aiter_pages 수정)

**작업**: 기존 asyncio 전환(PR #25에서 이미 완료·머지됨)이 실제로 안전한지 재검증하기 위해
독립된 서브에이전트 2명에게 서로 다른 관점(동시성/자원관리, 보안/데이터 무결성)으로 `src/kma`
전체 비동기 경로를 다시 감사시켰다.

**발견**: 두 리뷰어 모두 독립적으로 동일한 버그를 발견했다 — `ApiHubClient.aiter_pages()`
(`AsyncApiHubClient.iter_pages()`로도 노출)가 공용 `pagination.aiter_pages()` 헬퍼를 거치지
않고 `for offset in range(max_pages)` 루프를 직접 구현하고 있었다. `DataGoKrClient.aiter_pages()`
는 이미 `pagination.aiter_pages()`에 위임하는데(동기/비동기 대칭 원칙), APIHub 쪽만 예외였다.
그 결과 `max_pages`에 도달했는데 더 가져올 페이지가 남아있어도 동기 `iter_pages()`와 달리
`PaginationLimitWarning`을 내지 않고 조용히 데이터를 잘랐고, `start_page`/`max_pages`/`max_items`
입력값 검증도 없었다. `tests/*.py`에 `aiter_pages` 테스트가 전무해 CI로는 잡히지 않았다.

**구현 상세**:
- `apihub.py`에 `from .pagination import aiter_pages as _aiter_pages` 추가, `aiter_pages()`를
  `datagokr.py`의 패턴과 동일하게 `_aiter_pages(...)`에 위임하도록 재작성.
- 더 이상 쓰이지 않게 된 `_has_next_page` import와 로컬 `_body_item_count()` 헬퍼 제거
  (동일 로직이 `pagination._item_count()`에 이미 있었음).
- `tests/test_apihub.py`에 `PagingFakeSession`/`AsyncPagingFakeSession` fixture와 4개 테스트
  추가 — 동기/비동기 페이지 수집 대칭성, `PaginationLimitWarning` 발생 대칭성, 인자 검증
  대칭성. 수정 전 코드로 되돌려 새 테스트 2개가 실제로 실패함을 확인(회귀 방지 검증).
- 두 번째 관점(보안/자격증명/result-code 처리)에서는 실제 버그 없음 — 재시도·백오프·자격증명
  마스킹·`resultCode` 예외 매핑이 동기/비동기 경로에서 동일한 공용 함수를 공유함을 확인.
  (informational, 이번 작업 범위 아님) `DataGoKrClient`의 타입화 helper 다수가 async facade에
  대응 메서드가 없다는 completeness gap도 보고됐으나 버그/취약점은 아니라서 미조치.

**검증**: `pytest -q` 153 passed·12 live skipped(기존 149→153, 신규 4개), ruff/mypy 통과,
`KMA_RUN_LIVE=1`로 live e2e 재실행 — 9 passed·3 skipped(기존 결과와 동일, 3개는 서비스키 구독
범위 밖이라 이미 문서화된 스킵).

## 2026-08-18 (codex, quota 22 비재시도 분류 + XML 200-body 경로)

**작업**: 일일 한도 초과 `resultCode=22`를 `failure_kind="quota"`,
`retryable=False`로 바로잡고, JSON 요청에 XML 오류 envelope가 오는 경로도 같은 공통
분류로 연결했다.

**구현 상세**:
- `_http.raise_for_kma_xml_error_body()`가 namespace 유무와 무관하게
  `returnReasonCode`/`resultCode`와 메시지를 읽고 `raise_for_kma_result_code()`에 위임한다.
- `KmaClient`와 sync/async `DataGoKrClient`의 JSON parse 실패 직전에만 검사한다. XML이
  아니거나 코드가 없으면 기존 `KmaParseError`를 유지한다.
- JSON·XML 양쪽 `22` 회귀 테스트가 `result_code`, `failure_kind`, `retryable`을 모두
  단언해 같은 종류의 오분류 재발을 막는다.

**검증**: 전체 149 passed·12 live skipped, Ruff·mypy 통과.

## 2026-06-12 (claude, 중기예보 tm_fc 결측 폴백 — #20)

**작업**: 실서버 `MidFcstInfoService` 응답 row가 요청 `tmFc`를 에코하지 않아 `MidForecastItem.tm_fc`가 live에서 항상 `None`이 되던 결함 수정.

**구현 상세**:
- `_mid_items()`가 요청 params에 실제로 들어간 해석된 `tmFc`(`_resolve_tm_fc` 결과, 한 번만 계산되어 dict에 저장된 값)를 꺼내 `_mid_forecast_item(..., request_tm_fc=...)`로 전달.
- `_mid_forecast_item()`은 `tm_fc = 응답 row의 tmFc(있으면 우선) or request_tm_fc(폴백)`. 빈 문자열은 `str_or_none`이 `None`으로 정규화하므로 폴백 대상. `raw`에는 폴백 값을 주입하지 않고 원본 보존.
- `_mid_items`를 타는 4개 operation(`getMidFcst`/`getMidLandFcst`/`getMidTa`/`getMidSeaFcst`) 전부 일관 적용. mid helper는 동기 경로만 존재(async facade `AsyncDataGoKrClient`는 범용 `request`/`items`만 노출)하므로 seam 한 곳으로 전체 커버.
- 문서: `docs/datagokr.md` 중기예보 helper 절에 tmFc 비에코/폴백 규칙 추가, `CHANGELOG.md` 수정 항목 추가.

**테스트**:
- `tests/test_datagokr.py`에 회귀 4개: 4개 operation 모두 응답에 `tmFc` 없으면 요청값 폴백(+`raw` 미오염), 응답 `tmFc` 있으면 응답값 우선, 빈 문자열 `tmFc` 폴백, `when=` 자동 해석 경로에서 요청 param과 item 값 일치.
- 라이브 `test_live_data_gokr_mid_land_forecast_shape`에 `tm_fc` 12자리 보장 assert 추가.

**발견 경로**: python-krtour-map T-212e live full reload — dagster run `f044b091`이 `ValueError: 중기예보 tm_fc 형식 오류 — '' (12자리 필요)`로 실패. mock fixture가 `tmFc`를 항상 포함해 결측이 가려져 있었다.

## 2026-05-31 (claude, 라이브 테스트 확대 + 서비스키 이슈 재정리)

**작업**: 구독된 주요 서비스로 라이브 커버리지를 넓히고, 각 서비스의 키 구독 상태를 실측해 문서화.

**구현 상세 / 발견**:
- 라이브 테스트 3개 추가: 중기육상예보(`mid_land_forecast`), 단기예보 통보문(`land_forecast_message`), 단기예보(`KmaClient.forecast_short`). 각각 `KmaAuthError`(미구독)와 `NO_DATA`(resultCode 03)를 graceful 처리.
- 실측 결과 — **구독됨**: `VilageFcstInfoService_2.0`(단기/초단기), `MidFcstInfoService`(중기), `WthrWrnInfoService`(특보), APIHub 전반. **미구독(HTTP 403)**: `AsosDalyInfoService`, `AsosHourlyInfoService`, `VilageFcstMsgService`(통보문).
- `docs/live-test-key-issues.md`의 미구독/정상 표를 실측에 맞게 갱신.

**검증**: mock 130 passed, `ruff`/`mypy` 통과. 라이브 12개 중 9 passed / 3 skipped(ASOS 일·시간, 통보문 — 모두 미구독).

**상태**: `docs/tasks.md` 백로그(T-001~T-009)와 라이브 테스트 확대 작업 모두 완료.

## 2026-05-31 (claude, T-009 ApiCatalogEntry 대체 경로 메타)

**작업**: `ApiCatalogEntry`에 data.go.kr↔APIHub 대체 경로 안내 필드를 추가.

**구현 상세**:
- `has_apihub_equivalent: bool`, `apihub_equivalent_path: str | None` 필드 추가(`asdict()` 반영).
- 판정: data.go.kr operation의 `/api/typ02/openApi/{service}/{operation}`가 `APIHUB_ENDPOINTS` path 집합에 있으면 equivalent. `_apihub_openapi_paths()`를 `lru_cache`로 1회 계산하고, generated 모듈을 함수 내부에서 lazy import 해 import 순서 의존을 회피.
- 결과 검증: equivalent 109 operation / 21 dataset — `docs/datagokr-apihub-overlap.md`의 "정확 중복 operation 109 / dataset 21"과 정확히 일치.

**검증**: mock 130 passed(+1), `ruff`/`mypy` 통과. (카탈로그는 네트워크 무관이라 라이브 영향 없음.)

**상태**: `docs/tasks.md` 백로그(T-001~T-009) 전부 완료.

**다음 작업**: ASOS 활용신청 후 라이브 재검증, 라이브 커버리지 확대.

## 2026-05-31 (claude, T-007 테스트 갭 보완)

**작업**: 직접 커버되지 않던 모듈/경로에 단위 테스트 추가.

**구현 상세**:
- `tests/test_pagination.py` 신설(10개): `has_next_page`/`next_page_no` 경계, 문자열 metadata 허용, `iter_pages`의 `max_pages`·`max_items` 안전장치, 인자 검증, `start_page` 반영.
- `tests/test_apihub_endpoints.py`에 async generated 경로 테스트 4개: `acall_endpoint`(authKey 부착, sample params, bare query 순서 보존), `atext_endpoint` 파싱.
- `tests/test_cli.py`에 edge case 6개: 빈 `--param` key 거부, `--param` 값의 `=` 보존, 명시적 `--auth-key`, `now`/`forecast`의 latlon·nx/ny 경로, subcommand 누락.
- `tests/test_timeline.py`에 edge case 4개: 빈 입력, 동일 시간/격자/category 덮어쓰기 + raw 순서 보존, 격자 분리, 미지 category 무단위.

**검증**: mock 129 passed(+24), `ruff`/`mypy` 통과, 라이브 7 passed / 2 skipped 회귀 없음(소스 변경 없음).

**다음 작업**: T-009 — `ApiCatalogEntry` 중복/대체 경로 메타 추가.

## 2026-05-31 (claude, T-006 retry jitter)

**작업**: `_http.py`의 exponential backoff에 jitter를 적용해 thundering herd를 완화.

**구현 상세**:
- `_backoff_with_jitter(backoff_factor, attempt)` 추가. equal jitter로 `[base/2, base]` 구간에서 균등 분포(`base = backoff_factor * 2**attempt`). 기존 고정 backoff 대비 평균 대기는 비슷하게 유지하면서 동시 실패 클라이언트의 lockstep 재시도를 분산.
- sync `get_with_retries`와 async `async_get_with_retries`의 sleep을 헬퍼 호출로 교체.
- mypy `no-any-return` 회피 위해 명시적 `float(...)` 캐스트.

**테스트**:
- `tests/test_http.py` 신설: jitter 경계(`[base/2, base]`) 검증, `random.uniform` monkeypatch 결정성, retry-then-succeed(sync/async), 404 비재시도, 재시도 소진 등 6개.

**검증**:
- mock 105 passed(신규 6), `ruff`/`mypy` 통과.
- 라이브 7 passed / 2 skipped — 회귀 없음.

**다음 작업**: T-007 — 테스트 갭 보완(CLI/pagination/timeline/async generated).

## 2026-05-31 (claude, T-005 특보 전용 Pydantic 모델)

**작업**: `weather_warning_list()`(getWthrWrnList)가 범용 `DataGoKrItem` 대신 전용 타입 모델 `WeatherWarningItem`를 반환하도록 변경.

**구현 상세**:
- `models.py`에 `WeatherWarningItem`(stn_id/tm_fc/seq/title + raw + metadata) 추가. 빈 문자열 `None` 정규화.
- `datagokr.py`에 `_weather_warning_item` 빌더 추가, `weather_warning_list()`가 `_items_with_metadata` + 빌더로 타입 리스트 반환.
- 범용 dispatcher인 `weather_warning(operation, ...)`는 operation별 shape가 제각각이라 `DataGoKrItem` 유지(잘 정의된 list helper에만 타입 모델 적용).
- `__init__.py` export, 기존 mock 테스트를 신규 타입 필드 검증으로 갱신.

**라이브 검증 / 발견**:
- WthrWrnInfoService는 현재 service key로 **구독 확인됨**(ASOS와 달리 403 아님).
- 단, `getWthrWrnList`는 **조회 기간 최대 6일**(초과 시 resultCode 99) 및 활성 특보 없을 때 resultCode 03 `NO_DATA` 반환. 라이브 테스트는 현재 시각 기준 최근 3일로 조회하고 `NO_DATA`를 빈 결과로 정상 처리.
- `docs/live-test-key-issues.md`의 정상 엔드포인트 표에 WthrWrnInfoService와 제약을 기록.

**검증**:
- mock 99 passed, `ruff`/`mypy` 통과.
- 라이브 9개 중 7 passed / 2 skipped(ASOS 미구독).

**다음 작업**: T-006 — retry에 jitter 추가.

## 2026-05-31 (claude, T-004 ASOS 전용 Pydantic 모델 + 라이브 서비스키 이슈 문서화)

**작업**: `asos_daily_weather()`/`asos_hourly_weather()`가 범용 `DataGoKrItem` 대신 전용 타입 모델을 반환하도록 변경하고, 라이브 검증 중 발견한 서비스키 구독 이슈를 문서화.

**구현 상세**:
- `models.py`에 `AsosDailyItem`(stn_id/stn_name/date/avg·min·max_temperature/precipitation/avg_wind_speed/avg_humidity)와 `AsosHourlyItem`(stn_id/stn_name/observed_at/temperature/precipitation/wind_speed/wind_direction/humidity/pressure/sea_level_pressure) 추가. 빈 문자열은 `_float_or_none`/`_str_or_none`으로 `None` 정규화, 원본은 `raw` 보존.
- `datagokr.py`에 `_asos_daily_item`/`_asos_hourly_item` 빌더 추가, 두 helper가 `_items_with_metadata` + 빌더로 타입 리스트 반환.
- `__init__.py` export 및 기존 mock 테스트를 신규 타입 필드 검증으로 갱신.

**라이브 검증 / 서비스키 이슈**:
- 실서버 라이브 테스트 추가(`asos_daily`/`asos_hourly`). 현재 `DATA_GO_KR_SERVICE_KEY`로 호출 시 **HTTP 403 KmaAuthError** — ASOS 일/시간자료 서비스에 활용신청(구독) 미승인.
- 코드 결함이 아니므로 라이브 테스트는 `KmaAuthError`를 잡아 `pytest.skip` 처리(라이브 스위트 green 유지).
- `docs/live-test-key-issues.md` 신설: 게이트웨이별 서비스키 이슈/정상 엔드포인트 표와 갱신 절차 기록.

**결정**: ASOS는 모든 KMA 원본 컬럼을 타입화하지 않고 자주 쓰는 측정값만 노출 + `raw` 보존(MidForecastItem/Beach 모델과 동일 정책). 반환 타입 변경은 공개 API 변경이라 CHANGELOG에 기록.

**검증**:
- mock 99 passed, `ruff`/`mypy` 통과.
- 라이브 8개 중 6 passed / 2 skipped(ASOS 키 미구독).

**다음 작업**: T-005 — 특보 전용 Pydantic 모델 추가.

## 2026-05-31 (claude, T-003 async 패턴 일관화)

**작업**: `DataGoKrClient.aio()`/`ApiHubClient.aio()`가 `KmaClient.aio()`처럼 전용 async facade를 반환하도록 통일.

**구현 상세**:
- `datagokr.py`에 `AsyncDataGoKrClient`, `apihub.py`에 `AsyncApiHubClient` facade 클래스 추가. 동기 클라이언트를 감싸고 동기 메서드와 같은 이름(`request`/`items`/`open_api` 등)의 코루틴을 노출하며 내부적으로 `a`-prefixed 메서드에 위임.
- `aio()`/`aio_from_env()`가 raw 클라이언트 대신 facade를 반환하도록 변경. `__aenter__`/`__aexit__`/`aclose`/`from_env`와 `service_key`/`auth_key`·`config`·`closed` 속성 제공.
- `aiter_pages`는 async generator이므로 facade의 `iter_pages`는 `async def`가 아니라 underlying async generator를 그대로 반환.
- 기존 `a`-prefixed 메서드는 동기 클라이언트에 그대로 유지(직접 호출하는 기존 테스트/사용자 호환).
- `__init__.py`에 두 facade를 export하고 `__all__`에 추가.

**결정**: facade 생성자는 `**kwargs` 위임으로 기본값 drift를 피함. `aio()` 반환 타입 변경은 공개 API 변경이지만 T-003의 명시적 목표이며, datagokr/apihub `aio()`는 테스트/내부에서 사용되지 않아 회귀 위험 없음.

**검증**:
- mock 99 passed(facade 단위 테스트 2개 추가), `ruff`/`mypy` 통과.
- 라이브 테스트 6 passed — `DataGoKrClient.aio().items()`와 `ApiHubClient.aio().open_api()` 실서버 검증 2개 추가.

**다음 작업**: T-004 — ASOS 전용 Pydantic 모델 추가.

## 2026-05-31 (claude, T-002 result code 핸들링 통합)

**작업**: `client.py`의 `_raise_for_result_code()`와 `datagokr.py`의 `_raise_for_data_gokr_result_code()`에 중복돼 있던 result code → 예외 매핑을 `_http.py`의 공통 함수로 통합.

**구현 상세**:
- `_http.py`에 `raise_for_kma_result_code(code, message, *, provider, endpoint, label)` 추가. resultCode 매핑 정책({20,30,31} → auth, {04,99} → server/retryable, 22 → quota/retryable, 그 외 → request)을 단일 함수로 통합.
- `redact_credentials_in_text`를 헬퍼 내부에서 호출하므로 `_http.py`가 `.metadata`를 import (순환 없음 — metadata는 내부 import 없음).
- 두 클라이언트의 기존 private wrapper는 label/provider만 넘기는 얇은 호출로 축소, 호출부 시그니처 보존.
- client.py·datagokr.py의 미사용 예외/`redact_credentials_in_text` import 정리.

**검증**:
- `pytest -m "not integration"` 97 passed, `ruff` / `mypy` 통과.
- 라이브 테스트 4 passed (실서버 회귀 없음).

**다음 작업**: T-003 — async 패턴 일관화.

## 2026-05-31 (claude, T-001 HTTP 에러 핸들링 공통 추출)

**작업**: `client.py`, `datagokr.py`, `apihub.py`의 sync/async 6개 호출부에 중복돼 있던 HTTP status → 예외 매핑 코드를 `_http.py`의 공통 함수로 추출.

**구현 상세**:
- `_http.py`에 `raise_for_kma_http_error(exc, *, provider, endpoint, label, detail="")`와 `raise_for_kma_network_error(*, provider, endpoint, label)` 추가. `NoReturn` 타입으로 선언.
- status 매핑 정책(>=500 → `KmaServerError`/server/retryable, 401·403 → `KmaAuthError`/auth, 429 → `KmaRequestError`/rate_limit/retryable, 그 외 → `KmaRequestError`/request)을 한 곳으로 통합.
- `label`(메시지 prefix: "KMA"/"data.go.kr"/"APIHub")과 `provider`(예외에 저장되는 머신 값)를 분리. APIHub의 본문 에러 메시지는 `detail=` 인자로 suffix 부착.
- `from None`을 헬퍼 내부에서 유지해 기존 예외 chain suppression 동작 보존.
- 6개 호출부를 헬퍼 호출로 교체하고, apihub.py의 미사용 예외 import 정리.

**검증**:
- `pytest -m "not integration"` 97 passed, `ruff check .` / `mypy src/kma` 통과.
- 라이브 테스트 `KMA_RUN_LIVE=1 pytest tests/test_live_services.py` 4 passed (실서버 happy path 회귀 없음).
- `git diff --stat`: 순 98줄 절감 (145 +/243 -).

**다음 작업**: T-002 — result code 핸들링 통합.

## 2026-05-31 (codex, Windows worktree alias 복구 및 CodeGraph ignore 정리)

**작업**: Windows 기준 고정 worktree 경로 alias를 실제 checkout과 다시 맞추고, `.codegraph/`가 Git 상태에 나타나지 않도록 ignore 규칙을 정리.

**구현 상세**:
- Windows에서 기대하는 `F:\dev\kma-codex`, `F:\dev\kma-claude`, `F:\dev\kma-antigravity` 경로가 실제 worktree를 가리키도록 junction을 복구.
- `F:\dev\kma-codex` worktree를 detached HEAD에서 `codex/windows-path-fix` 브랜치로 재연결해 작업 기준 경로를 정상화.
- 루트 `.gitignore`에 `.codegraph/`를 추가해 로컬 CodeGraph 산출물이 `git status`를 오염시키지 않도록 정리.

**검증**:
- `C:\Program Files\Git\cmd\git.exe -C F:/dev/kma-codex status --short --branch` 확인.
- `C:\Program Files\Git\cmd\git.exe -C F:/dev/kma-codex check-ignore -v .codegraph .codegraph/codegraph.db` 확인.

**다음 작업**: T-001 — HTTP 에러 핸들링 공통 추출.

## 2026-05-31 (antigravity, 에이전트 고정 worktree prefix 변경 및 CodeGraph 초기화)

**작업**: 에이전트 고정 worktree의 경로 prefix를 `kma-*`에서 프로젝트 명칭인 `python-kma-api-*`로 전면 개편하고, 로컬 디렉토리에 각 에이전트 전용 worktree 생성 및 `codegraph init -i`를 완료함.

**구현 상세**:
- 실제 Git worktree 생성: detached HEAD 상태로 `python-kma-api-codex`, `python-kma-api-claude`, `python-kma-api-antigravity` 워크트리를 `F:\dev` 아래 구축.
- CodeGraph 초기화: 각 워크트리로 이동하여 `codegraph init -i`로 전체 색인을 수행 (디바이스별 약 1.7초 만에 38개 파일, 1,397개 노드 완벽 색인).
- MCP 및 에이전트 설정 갱신: `.gemini/mcp.json`, `antigravity.json`, `claude.json`, `codex.json`, `.codex/config.toml` 경로를 `F:\dev\python-kma-api-*` 형태로 업데이트.
- 문서 연동: `AGENTS.md` 및 `CLAUDE.md` 내 에이전트 worktree 설명 수정.
- 형상 관리: `feat/python-kma-api-worktrees` 브랜치를 생성하여 PR #7 발급, `main` 브랜치에 로컬 머지 후 push 및 임시 브랜치 완벽 정리.

**검증**:
- `git worktree list`를 통해 3개 워크트리 실제 등록 확인.
- 각 워크트리 내부 `.codegraph/` 색인 데이터 존재 확인.
- 품질 게이트 (`pytest -q`, `ruff check`, `mypy`) 무사 통과.

**다음 작업**: T-001 — HTTP 에러 핸들링 공통 추출.

## 2026-05-31 (antigravity, maplibre-vworld-js 스타일 및 MCP 설정 도입)

**작업**: `maplibre-vworld-js` 프로젝트의 에이전트 개발 스타일, 고정 worktree 정책, AI용 가이드 문서, 그리고 MCP 설정을 가져와서 본 프로젝트에 적합하게 적용 및 PR 머지 완료.

**구현 상세**:
- MCP 서버 설정 도입: `.gemini/mcp.json`, `antigravity.json`, `claude.json`, `codex.json`, `.codex/config.toml` 신설 (각각 kma-antigravity, kma-claude, kma-codex worktree 및 codegraph CWD 연동).
- 에이전트 실행 권한 확장: `.claude/settings.local.json`을 수정하여 git, ruff, mypy, pytest 등의 실행 권한 추가.
- 에이전트 개발 가이드 및 스타일 문서 도입:
  - `AGENTS.md` 업데이트 (에이전트 고정 worktree 규칙, 개발 환경 정책, DO NOT 목록 보강).
  - `CLAUDE.md` 신설 (프로젝트 빠른 컨텍스트, 에이전트 고정 worktree 및 품질 검증 명령어 명시).
  - `AI_AGENT_GUIDE.md` 신설 (소비자 앱 AI 어시스턴트 컨텍스트 가이드).
- 품질 검증: `pytest`, `ruff check`, `mypy src/kma` 로컬품질 통과 확인.
- 형상 관리: `feat/style-and-mcp-settings` 브랜치를 생성하여 푸시 후 `gh pr create`로 PR #6 생성, `main` 브랜치에 로컬 머지(FF) 후 push 및 브랜치 정리 완수.

**검증**:
- `.venv/bin/python -m pytest -q` 통과: 97 passed, 4 skipped.
- `ruff check .` 통과.
- `mypy src/kma` 통과.

**다음 작업**: T-001 — HTTP 에러 핸들링 공통 추출.

## 2026-05-27 (codex, python-kraddr-base 의존성 제거)

**작업**: `python-kraddr-base` 런타임 의존성과 외부 장소 DTO 기반 좌표 입력을 제거하고, 자체 `LatLon`/`GridPoint`/mapping 기반 위치 표면으로 정리.

**구현 상세**:
- `pyproject.toml`의 `python-kraddr-base` 의존성을 제거.
- `locations.py`, client/model/timeline 경계에서 외부 DTO와 `.coordinate` 흐름을 제거하고 `latlon`/`grid` helper 중심으로 정리.
- README, `kma-api.md`, 테스트 가이드, resume, tasks, changelog에서 위치 타입 설명을 갱신.
- 관련 테스트를 `LatLon`/`GridPoint`/mapping 입력 기준으로 수정.

**검증**:
- `.venv/bin/python -m pytest -q -s` 통과: 97 passed, 4 skipped.
- `.venv/bin/python -m ruff check .` 통과.
- `.venv/bin/python -m mypy src/kma` 통과.

**다음 작업**: T-001 — HTTP 에러 핸들링 공통 추출.

## 2026-05-23 (claude, 코드 리뷰 + 개발 프로세스 도입)

**작업**: 전체 코드베이스 리뷰 수행 및 python-kraddr-geo 프로젝트의 개발 방향성/방식을 본 프로젝트에 도입.

**구현 상세**:
- `_parsing.py` 공유 모듈 추출: `client.py`와 `datagokr.py`에 중복 정의된 `_float_or_none`, `_int_or_none`, `_str_or_none`을 공통 모듈로 통합.
- 개발 프로세스 문서 도입: `docs/resume.md`(재개 가이드), `docs/journal.md`(작업 일지), `docs/decisions.md`(ADR), `docs/tasks.md`(태스크 백로그), `docs/agent-guide.md`(에이전트 협력 표준) 생성.
- `AGENTS.md` 보강: 작업 후 체크리스트, 작업 시작 전 확인 목록 추가.

**리뷰 주요 발견**:
- HTTP 에러 핸들링 코드가 3개 클라이언트 × 2(sync/async) = 6곳에 ~30% 중복
- result code 핸들링(`_raise_for_result_code` vs `_raise_for_data_gokr_result_code`) 중복
- `DataGoKrClient.aio()`와 `ApiHubClient.aio()`가 별도 async facade 없이 같은 타입 반환
- data.go.kr/APIHub 109개 정확 중복 operation이 잘 문서화되어 있으나 통합 facade나 fallback 없음
- 타입화 모델이 4개 단기예보 endpoint에만 있고, ASOS/특보 등은 `DataGoKrItem(raw=dict)` 범용 wrapper

**다음 작업**: T-001 — HTTP 에러 핸들링 공통 추출.
