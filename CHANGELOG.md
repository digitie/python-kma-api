# 변경 이력

## 2026-12-23 — 초단기실황을 15분 뒤부터 조회

- `ULTRA_SRT_NCST_DELAY`를 40분에서 15분으로 줄였다. `KmaClient.now()`·`latest_ultra_srt_ncst_base()`·`base_available_at()`·`cache_expire_at()`이 모두 이 값을 따른다. `HH:15`~`HH:39`에 부르면 이제 한 시간 앞이 아니라 그 시각의 관측을 고른다.
- 자료가 아직 없으면 전과 같이 빈 `WeatherSnapshot`이다. 한 번만 조회하고 직전 시각으로 물러나지 않는다. 필요하면 호출자가 한 시간 앞의 `when`을 넘긴다(`kma-api.md` 5절).

## 2026-12-22 — Python 3.12 통일

- Python 기준을 3.12로 올렸다(`requires-python >=3.12`). 쓰는 앱이 모두 3.12다. CI도 3.12 하나로 돌린다. 공개 API와 해석 결과는 그대로다.

## 2026-12-02 — 형식 변경 감지

- 타입 endpoint 16개가 응답마다 "모델 필드 → 원천 alias" 표로 형식 변경을 검사한다. 원천이 보내던 필드가 모든 행에서 키째로 사라지면 조용히 `None`을 채우지 않고 `KmaSchemaDriftError`(`KmaParseError` 하위, `retryable=False`)를 낸다. 값이 빈 것·희소 필드·새 키 추가는 실패가 아니다.
- 초단기실황은 읽는 category 코드가 하나도 없으면(코드 체계 변경) 실패한다. 중기예보는 일차 번호가 바뀌는 키 묶음(`wf*`·`rnSt*`·`taMin*`·`taMax*`·`wh*`) 중 하나만 있으면 된다.
- 초단기예보·단기예보·해수욕장 예보도 category 코드 표를 본다: 읽는 코드가 하나도 없으면 실패, 완결 응답에서 늘 오던 코드가 빠지면 경고. 초단기실황은 T1H가 없으면 실패하고 나머지 코드가 빠지면 경고한다.
- 형식 변경은 매번 `logging.getLogger("kma")` WARNING으로도 남는다(값 없음). 경고 위치는 두 클라이언트 모두 공개 메서드의 호출자다.
- `KmaClient`/`DataGoKrClient`에 `schema_drift="raise"|"warn"`(기본 raise)을 더한다. 2026-12-02 실제 응답 표본 16개 endpoint를 `tests/data/`에 남겼다.

## 2026-11-30 — 중기예보 18시 1회 발표

- data.go.kr 「기상청_중기예보 조회서비스」가 "2026.11.26. 이후 18시 1회 발표"로 바뀌었다. `latest_mid_fcst_base()`/`latest_mid_fcst_time()`은 2026-11-27부터 18시 발표만 고르고(그 전 낮에는 전날 18시), `cache_expire_at()`의 다음 발표도 같은 일정을 따른다. 2026-11-26까지는 기존 06·18시 2회 그대로다.
- 날짜별 발표 시각 `mid_fcst_publish_hours()`를 공개한다. `MID_FCST_PUBLISH_HOURS`는 현재 일정 `(18,)`이고, 이전 일정은 `MID_FCST_LEGACY_PUBLISH_HOURS`다.

## 2026-11-15 — 초당 호출 한도 23의 제한된 복구

- JSON/XML `resultCode=23`을 HTTP 429와 같은 `rate_limit`·`retryable=True`로 분류한다. 작은 표준 오류 envelope만 기존 HTTP 재시도 예산으로 복구하며 각 시도에 공통 TPS와 백오프·`Retry-After`를 적용한다.
- 일일 한도 22·인증·03·알 수 없는 오류의 기존 분류와 정상 대용량 응답의 단일 해석 경로를 유지한다. 새 설정·중첩 재시도·실 API 호출은 추가하지 않는다.

## 2026-10-23 — typed pagination receipt

- `ResponseMetadata.pagination`/`PaginationReceipt`로 페이지 완결 정보를 가산한다. 제공자 metadata/행 수 불일치와 중간 NO_DATA의 부분 성공을 거부한다. metadata 생략 응답의 기존 값·첫 NO_DATA03 빈 결과는 유지한다.

`python-kma-api`의 주요 변경 사항을 기록합니다.

## 0.1.0 - 미배포

### 비동기 전용 전환

- 네트워크 클라이언트를 단일 async API로 통합하고 Async/aio 별칭을 제거했다.
- 공통 AsyncTokenBucket의 max_rps/rate_limiter로 첫 송신·재시도·redirect TPS를 제어한다.
- 생성기·CLI·디버그·페이지도 같은 계약을 적용하며 기존 모델·파싱·NO_DATA03 동작을 유지한다.


### 수정

- 단기예보 Missing 센티널(활용가이드: `+900` 이상·`-900` 이하)이 측정값으로 실리던 문제 수정.
  관측이 없는 격자의 `getUltraSrtNcst`가 `REH/VEC -998`, `RN1/WSD/UUU/VVV -998.9`,
  `T1H -999`를 돌려주면 `WeatherSnapshot.humidity == -998`, `temperature == -999.0`처럼
  그대로 들어갔다. 이제 `WeatherSnapshot`의 `temperature`/`humidity`/`wind_speed`/
  `wind_direction`/`precipitation`과 `ForecastItem.value`/`BeachForecastItem.value`
  (`ForecastTimepoint.values`)는 Missing이면 `None`이다. 원문은 `raw`에 남는다.
  - 새 public helper `kma.is_missing(value)`와 `kma.KMA_MISSING_ABS_THRESHOLD`(`Decimal("900")`).
    `None`/빈 문자열/공백과 유한한 `abs(v) >= 900`이면 `True`, 숫자가 아닌 라벨과
    `NaN`/`Infinity`는 `False`(센티널이 아니며 유효성은 호출자 몫).
  - 타입 변경: `ForecastItem.value`/`BeachForecastItem.value`는 `str | float | None`,
    `ForecastTimepoint.values`는 `dict[str, str | float | None]`. 빈 `fcstValue`도 이제 `""` 대신 `None`.
    빈 `RN1` 관측은 `0.0` 대신 `None`(관측 없음은 강수 0이 아니다).
  - 적용하지 않은 필드: ASOS 일·시간 자료(기압 `pa`/`ps`는 정상값이 900 hPa를 넘는다, 별도 서비스),
    해수욕장 파고·수온·조위(`tilevel`은 cm 단위로 900을 넘을 수 있다, 별도 관측망), 격자 `nx`/`ny`.
    공용 `float_or_none`/`int_or_none`은 그대로 두고 단기예보 전용 `kma_value_or_none`/
    `kma_int_or_none`을 추가해 해당 필드에만 쓴다.
- `getUltraSrtNcst`/`getUltraSrtFcst`/`getVilageFcst` 응답이 요청한 페이지 하나를 넘으면
  `KmaClient._fetch_items()`가 재시도 불가 `KmaParseError("KMA response has more items than
  the requested page size")`로 즉시 실패하던 문제 수정. 단기예보(`getVilageFcst`)는 3일치를
  3시간 간격 최대 십수 개 카테고리로 발표하므로 한 base_time에 실제로 발표된 카테고리 수에 따라
  1,000행 페이지를 넘을 수 있고, 그때마다 정상 응답을 파싱하지 않고 실패시켰다(운영에서 저녁 시간대에
  걸쳐 여러 시간 연속 실패가 관측됨). `_fetch_items()`가 이제 `pageNo`를 늘려가며
  `has_next_page()`가 거짓이 될 때까지 계속 가져와 합치고, 응답이 끝을 알리지 않는 경우를 대비해
  `_MAX_FETCH_PAGES=20`으로 상한을 둔다.
- asyncio 전환 재검증을 위한 2인 적대적 리뷰어 서브에이전트(동시성/자원관리 관점, 보안/데이터
  무결성 관점) 감사에서 발견·검증된 버그 수정: `ApiHubClient.aiter_pages()`/
  `AsyncApiHubClient.iter_pages()`가 공용 `pagination.aiter_pages()` 헬퍼를 거치지 않고
  자체 루프를 재구현해, `max_pages` 안전장치에 걸려 더 가져올 페이지가 남았을 때 동기
  `iter_pages()`와 달리 `PaginationLimitWarning` 없이 조용히 데이터를 잘라내고, `start_page`/
  `max_pages`/`max_items` 입력값 검증도 건너뛰던 문제 수정. 동기 `DataGoKrClient.aiter_pages()`가
  이미 따르던 것과 동일하게 공용 헬퍼에 위임하도록 정렬. 두 리뷰어 모두 다른 관점(동시성 안전성,
  자격증명 마스킹, result-code 처리, 응답 검증 대칭성)에서는 실제 버그를 찾지 못함(재시도/백오프
  로직, 자격증명 마스킹, `resultCode` 예외 매핑은 동기/비동기 경로가 동일한 공용 함수를 공유함을
  확인).
- 4인 전문 리뷰어 서브에이전트의 적대적 코드 리뷰로 발견·검증된 버그 수정: `iter_pages()`가 응답
  body의 `pageNo`를 그대로 신뢰해 다음 페이지를 계산하다가 그 값이 없거나 항상 고정값이면 같은
  페이지를 최대 `max_pages`번 중복 재요청하며 서로 다른 페이지인 것처럼 반환하던 문제, `pageNo`/
  `numOfRows`/`totalCount`가 `"10.0"` 같은 소수점 형태로 오면 파싱에 실패해 `has_next_page()`가
  더 가져올 페이지가 있는데도 조용히 순회를 멈추던 문제, `header: null` 같은 비정상 JSON envelope가
  `KmaParseError` 대신 처리되지 않은 `AttributeError`를 던지던 문제, `ApiHubResponse.text`가 실제
  응답 `Content-Type`의 charset이 아니라 httpx 기본 추정치로 디코딩되던 문제, `ApiHubClient`의
  `open_api`/`aopen_api`가 결과 코드를 확인하지 않고 오류 응답을 성공으로 반환하던 문제,
  `base_url`을 검증 없이 받아들이던 문제(APIHub 호스트 allowlist 추가) 등. `iter_pages`/`aiter_pages`
  가 `max_pages`에 도달했는데 더 가져올 페이지가 남아있으면 `PaginationLimitWarning`을 발생시키도록
  개선. GitHub Actions CI(`lint`/`typecheck`/`test`) 추가.
- data.go.kr 일일 quota 초과 `resultCode=22`를 즉시 재시도 불가한
  `KmaRequestError(failure_kind="quota", retryable=False)`로 분류. JSON 응답뿐 아니라
  HTTP 200 `OpenAPI_ServiceResponse` XML 오류 envelope도 같은 분류를 사용한다.
- 중기예보 `MidForecastItem.tm_fc`가 live에서 항상 `None`이 되던 결함 수정 (#20). 실서버 `MidFcstInfoService` 응답 row는 요청의 `tmFc`를 에코하지 않으므로, 응답 row에 `tmFc`가 없거나 빈 문자열이면 요청에 실제로 사용한 해석된 `tmFc`(자동 선택 포함)로 폴백한다. 응답 row에 `tmFc`가 있으면 그 값을 우선하고, `raw`에는 폴백 값을 주입하지 않는다. `_mid_items`를 타는 `getMidFcst`/`getMidLandFcst`/`getMidTa`/`getMidSeaFcst` 전부에 적용.
- data.go.kr result code `03`(NODATA_ERROR)을 `KmaRequestError` 대신 **정상적인 빈 결과**로 정규화 (#18). `DataGoKrClient`(특보 `weather_warning_list`, 중기예보 등)와 `KmaClient`(단기예보) 공통 unwrap 단계에서 `body.items.item = []`, `totalCount = 0`으로 반환하므로 특보 없는 평시 구간 rolling-window 조회가 빈 list로 떨어진다. 인증(`20`/`30`/`31`)·서버(`04`/`99`)·기타 오류 코드 정책은 기존과 동일.

### 변경

- Windows 기준 고정 worktree 경로 운용에서 `.codegraph/` 로컬 산출물이 Git 상태에 나타나지 않도록 루트 `.gitignore`를 정리.
- `DataGoKrClient.aio()`/`aio_from_env()`와 `ApiHubClient.aio()`/`aio_from_env()`가 `KmaClient.aio()`처럼 전용 async facade(`AsyncDataGoKrClient`, `AsyncApiHubClient`)를 반환하도록 변경. facade는 동기 메서드와 같은 이름의 코루틴을 노출하며 `async with`를 지원. (기존 `a`-prefixed 메서드는 동기 클라이언트에 그대로 유지)
- `DataGoKrClient.asos_daily_weather()`/`asos_hourly_weather()`가 범용 `DataGoKrItem` 대신 전용 타입 모델 `AsosDailyItem`/`AsosHourlyItem` 리스트를 반환하도록 변경. 자주 쓰는 측정값을 타입화하고 빈 문자열은 `None`으로 정규화하며 원본은 `raw`에 보존.
- `DataGoKrClient.weather_warning_list()`가 범용 `DataGoKrItem` 대신 전용 타입 모델 `WeatherWarningItem` 리스트를 반환하도록 변경.
- 재시도 backoff에 equal jitter를 적용해 동시 실패한 클라이언트들이 같은 시점에 몰려 재시도하는 thundering herd를 완화 (sleep 구간 `[base/2, base]`).

### 추가

- `ApiCatalogEntry`에 `has_apihub_equivalent: bool`과 `apihub_equivalent_path: str | None` 필드를 추가해, data.go.kr operation이 APIHub `typ02/openApi`에도 같은 경로로 존재하는지 UI에서 안내 가능. `asdict()`에도 반영.
- 전용 async facade 클래스 `AsyncDataGoKrClient`, `AsyncApiHubClient`를 public export에 추가.
- ASOS 일/시간 자료 전용 Pydantic 모델 `AsosDailyItem`, `AsosHourlyItem`를 public export에 추가.
- 기상특보 목록 전용 Pydantic 모델 `WeatherWarningItem`를 public export에 추가.

- `getUltraSrtNcst`, `getUltraSrtFcst`, `getVilageFcst`, `getFcstVersion`을 다루는 초기 `KmaClient`.
- KMA LCC DFS 격자 변환 함수 `to_grid()`, `to_latlon()`.
- 초단기실황, 초단기예보, 단기예보 발표시각을 KST 기준으로 계산하는 helper.
- endpoint별 `SKY`, `PTY` 라벨 매핑.
- `PCP`, `SNO`의 한국어 범주 문자열을 보존하는 안전한 값 처리.
- 인증, 요청, 서버, 파싱 오류를 구분하는 예외 계층.
- JSON 출력 CLI.
- `apis.data.go.kr/1360000`의 다른 KMA 서비스 호출을 위한 `DataGoKrClient`.
- APIHub `authKey` 호출, `typ02/openApi` helper, 포털 탐색 parser를 제공하는 `ApiHubClient`.
- APIHub 공식 목록 기반 470개 함수형 endpoint 래퍼를 제공하는 `ApiHubGeneratedClient`.
- APIHub TXT 응답을 row 구조로 바꾸는 `text_table()`과 이미지 bytes에서 포맷/크기를 읽는 `image()` helper.
- APIHub path를 호출하는 CLI 명령.
- APIHub endpoint 래퍼를 재생성하는 `tools/update_apihub_endpoints.py`와 전체 함수 목록 문서.
- 클라이언트 파싱, 시간 규칙, 좌표 변환, 코드 매핑, APIHub 래퍼, CLI 동작을 검증하는 오프라인 단위 테스트.
- `.env.local`과 `KMA_RUN_LIVE=1`로만 실행되는 APIHub/data.go.kr 실서버 integration 테스트.
- APIHub 401/403을 `KmaAuthError`로 변환하고 응답 URL/예외에서 인증키를 가리는 보호 로직.
- 외부 프로그램에서 좌표계를 명확히 다룰 수 있는 `LatLon`, `GridPoint`, `normalize_location()` public API.
- KMA endpoint/category/code 문자열 오타를 줄이는 `KmaEndpoint`, `WeatherCategory`, `SkyCode`, `ObservedPrecipitationType`, `ForecastPrecipitationType` enum.
- `ForecastItem`과 `WeatherSnapshot`의 `grid`, `latlon`, `category_enum`, `unit` helper 속성.
- data.go.kr 문서의 `serviceKey`/`ServiceKey` 표기 차이를 처리할 수 있는 `service_key_param` 설정.
- public 응답 모델을 frozen Pydantic v2 모델로 전환하고 `model_dump()`, `model_dump_json()`, JSON Schema를 지원.
- 권장 public API 목록과 `__all__` 정렬.
- 명시적 좌표 변환 alias `wgs84_to_kma_grid()`, `kma_grid_to_wgs84()`.
- provider provenance를 담는 `ResponseMetadata`와 인증 파라미터를 제거하는 `sanitize_request_params()`.
- sanitized params 기반 `make_cache_key()`와 data.go.kr pagination helper.
- `ForecastItem` row를 시간대별 `ForecastTimepoint`로 묶는 `pivot_forecast_items()` helper.
- 발표주기 기반 `base_available_at()`, `cache_expire_at()`, 중기예보 `latest_mid_fcst_base()`/`latest_mid_fcst_time()` helper.
- 중기예보 row를 보존하는 `MidForecastItem` 및 `DataGoKrClient.mid_*` helper.
- 공공데이터포털 `기상청` 오픈 API 검색에서 확인한 주요 미구현 서비스(ASOS, 특보, 통보문, 관광코스, 생활기상지수, 지진정보)를 감싸는 `DataGoKrClient` helper와 `DataGoKrItem` 모델.
- 공공데이터포털 `기상청` 오픈 API 검색 전체 페이지에서 제목이 `기상청`으로 시작하는 86개 항목만 담은 `KMA_DATA_GOKR_DATASETS` 카탈로그와, 기존 `serviceKey` gateway 38개/operation 160개를 dataset id로 호출하는 helper.
- 공공데이터포털 `BeachInfoservice` 6개 operation을 감싸는 `DataGoKrClient.beach_*` helper와 해수욕장 row 모델.
- `KmaError` 계층의 `failure_kind`, `retryable`, provider/endpoint/status/result metadata.
- 복사/붙여넣기 공백을 제거하는 인증키 정규화와 `.env`/`.env.local` 로컬 키 로딩.
- 데이터셋명, gateway, operation, 인증키 링크를 제공하는 `api_catalog()`와 선택 실행용 Streamlit 디버그 화면.
- README, API 레퍼런스, 에이전트 가이드, 트러블슈팅, 테스트 가이드, 반복 실수 방지 문서.

### 제거

- `python-kraddr-base` 런타임 의존성과 외부 장소 DTO 기반 위치 입력 지원을 제거. 좌표 입력은 `LatLon`, `GridPoint`, mapping, `lat/lon`, `nx`/`ny`로 제공.
- 비기상청 도로 날씨 클라이언트와 관련 테스트/문서를 제거. 해당 기능은 `python-krex-api`에서 관리.
