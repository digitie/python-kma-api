# RESUME — 작업 재개 가이드

## 2026-12-23 초단기실황 대기 15분

- `ULTRA_SRT_NCST_DELAY`를 15분으로 바꿨다. 다음 한 작업: weather가 고정 SHA를 올리고 배포 첫날 빈 응답과 물러난 횟수를 본다. 늦는 시각이 반복되면 이 값을 다시 정한다.

## 현재 상태 — 2026-11-15 초당 제한 23 복구

- 표준 JSON/XML 23을 `rate_limit`·`retryable=True`로 분류하고 작은 오류 envelope(16KiB 이하)만 기존 HTTP 재시도 예산에서 복구한다. 최종 오류의 타입·키 가림과 22/auth/03/unknown 계약, 정상 대용량 단일 해석 경로는 유지한다.
- 수정 전 새 회귀 13개 실패를 재현했다. 수정 후 집중 WSL 128개와 전체 오프라인 WSL/Docker 각각 306개·14 subtests 통과/12 integration 제외를 확인했다. 서로 겹치는 결과를 합산하지 않는다. 네트워크 호출·설치·배포·커밋/푸시는 하지 않았다.
- 다음 한 작업: 상위 담당자가 변경을 PR/CI로 정산한 뒤 소비자 앱의 SDK SHA를 고정해 반영한다. 기존 F 드라이브 원본과 다른 작업자의 변경은 보존했다.

## 2026-10-23 — typed 페이지 완결 receipt (구현·검증 중)

- Weather 성공 export가 부분 KMA 응답을 전체 집합으로 오인하지 않도록 `ResponseMetadata.pagination`과 공개 frozen `PaginationReceipt`를 추가한다. typed now/forecast는 페이지 echo·고정 totalCount/numOfRows·페이지별/누적 실제 행 수를 검증한다. 불일치는 typed KmaParseError이며 metadata 생략 레거시는 값을 유지하되 complete=False다.
- 첫 NO_DATA03은 기존 정상 빈 결과를 유지하며 now snapshot에는 명시0 receipt가 남는다. 중간 페이지03은 부분 성공으로 반환하지 않는다. 빈 예보 list에는 item metadata가 없으므로 그것만으로 정상0 완결을 승인하지 않는다.
- pagination complete는 원천 페이지/행 수 증거이며 항목 의미·유일성·발표 revision·downstream 전체 scope 권위를 대신하지 않는다. Weather의 collector/3B/실제API 배선·운영 적용은 별도다.
- Windows Python3.10 집중38 PASS·전체263 PASS/12 live deselected/14 subtests, Ruff·mypy26개파일 PASS. CI·2리뷰·live는 진행 중이다. 기존 로컬 .venv에 pytest-asyncio가 없어 거절된 환경 실패를 별도 전용 dev venv로 해소했고 기존 .venv/미커밋 .gitignore/.claude는 변경하지 않았다.

2026-09-14: 비동기 전용 및 공통 TPS 전환 완료. 검증/실제 API 결과는 verification-async-tps.md에 기록한다.

새 에이전트 세션이 시작될 때 "지금 어디까지 했고, 다음은 뭐 하면 되나"를 한 화면에서 답한다.

## 현재 진척도 (2026-09-14 갱신)

- ✅ Windows 기준 고정 worktree alias 복구 및 `.codegraph/` Git 상태 노이즈 제거
- ✅ `KmaClient` 타입화 단기예보 4개 endpoint (`getUltraSrtNcst`, `getUltraSrtFcst`, `getVilageFcst`, `getFcstVersion`)
- ✅ `DataGoKrClient` data.go.kr 범용 `{service}/{operation}` 호출 + 86개 dataset 카탈로그
- ✅ `DataGoKrClient` 주요 서비스 helper 20개+ (중기예보, ASOS, 특보, 통보문, 관광, 생활기상지수, 지진/쓰나미)
- ✅ `DataGoKrClient` 해수욕장 날씨 helper 6개 (전용 Pydantic 모델)
- ✅ `ApiHubClient` 범용 path 호출 + 탐색 기능 (서비스 목록, endpoint sample 추출)
- ✅ `ApiHubGeneratedClient` 470개 함수형 endpoint wrapper
- ✅ data.go.kr/APIHub 중복 109개 operation 문서화 (`docs/datagokr-apihub-overlap.md`)
- ✅ 좌표 변환 (WGS84 ↔ KMA LCC DFS 격자), `LatLon`/`GridPoint`
- ✅ 외부 장소 DTO 의존성 제거, `LatLon`/`GridPoint`/mapping 기반 위치 입력으로 정리
- ✅ `ForecastTimepoint` 피벗 + `pivot_forecast_items()` 시계열 helper
- ✅ 예외 계층 (`KmaError` → `Auth`/`Request`/`Server`/`Parse`)
- ✅ 인증값 보안 (redaction, sanitize, `.env` 로딩)
- ✅ 165개 테스트 (153 mock + 12 live, 라이브는 키 구독에 따라 일부 skip), ruff/mypy 통과
- ✅ httpx 비동기 전용 세션과 공통 토큰 버킷
- ✅ `_parsing.py` 공유 파싱 도우미 추출 (PR #3)
- ✅ `maplibre-vworld-js` 에이전트 스타일, 고정 worktree 규칙, AI용 가이드 문서, MCP 설정 도입 및 PR 머지 완료
- ✅ 에이전트 고정 워크트리(`python-kma-api-*`) 실제 생성 및 CodeGraph 색인(`codegraph init -i`) 완료
- ✅ HTTP 에러 핸들링 공통 추출 — `raise_for_kma_http_error()` / `raise_for_kma_network_error()` (T-001, 6곳 통합)
- ✅ result code 핸들링 통합 — `raise_for_kma_result_code()` (T-002)
- ✅ async 패턴 일관화 — 공개 클라이언트에 비동기 메서드 통합, 별도 facade 제거 (T-003)
- ✅ ASOS helper 전용 Pydantic 모델 — `AsosDailyItem`/`AsosHourlyItem` (T-004)
- ✅ 특보 전용 Pydantic 모델 — `WeatherWarningItem`, `weather_warning_list()` 적용 (T-005)
- ✅ retry에 jitter 추가 — `_backoff_with_jitter()` equal jitter (T-006)
- ✅ 테스트 갭 보완 — pagination/async generated/CLI/timeline edge case (T-007, `_http` retry는 T-006)
- ✅ `ApiCatalogEntry` 대체 경로 메타 — `has_apihub_equivalent`/`apihub_equivalent_path` (T-009)
- ✅ 라이브 테스트 확대(중기예보/통보문/단기예보) + 서비스키 구독 상태 실측 문서화 (`docs/live-test-key-issues.md`)
- ✅ data.go.kr NO_DATA(03)를 빈 결과로 정규화 (#18, PR #19)
- ✅ 중기예보 `MidForecastItem.tm_fc` live 결측 수정 — 요청 `tmFc` 폴백 (#20)
- ✅ `resultCode=22` 일일 quota 비재시도 분류 + HTTP 200 XML 오류 envelope 경로 고정
- ✅ asyncio 전환 재검증 2인 적대적 리뷰 — `ApiHubClient.aiter_pages()`가 공용 `pagination.aiter_pages()`
  를 우회해 `PaginationLimitWarning`/입력 검증을 누락하던 동기·비동기 비대칭 버그 수정 (2026-09-11)

## 다음 한 작업 (1시간 이내 분량)

`docs/tasks.md`의 백로그가 모두 비었다(T-001~T-009 완료). 다음 후보:
- ASOS·통보문(VilageFcstMsgService) 서비스키 활용신청 후 `docs/live-test-key-issues.md`의 skip 테스트 재검증.
- 라이브 커버리지 추가 확대(지진/태풍/생활기상지수 등) 및 서비스키 이슈 지속 기록.
- HTTP 에러/parse 핸들링의 추가 통합 여지 검토.

## 작업 시작 전 확인할 것

- [ ] `AGENTS.md`의 "반드시 지킬 것"과 "모듈 지도" 다시 읽기
- [ ] `SKILL.md` "프로젝트 불변조건" 다시 읽기
- [ ] `docs/api-coverage.md`의 현재 구현 범위 확인
- [ ] 마지막 `docs/journal.md` 엔트리 읽기
- [ ] 관련 `docs/decisions.md` ADR 확인

## 알려진 함정

- **좌표 입력 범위**: 외부 장소 DTO를 직접 받지 않습니다. 앱 경계에서는 `LatLon`, `GridPoint`, 또는 `{"latitude": ..., "longitude": ...}` mapping으로 변환한 뒤 넘깁니다.
- **data.go.kr 인증키 인코딩**: `params=`로 보낼 때는 Decoding 키를 써야 이중 인코딩 방지. Encoding 키를 쓰면 `SERVICE_KEY_IS_NOT_REGISTERED_ERROR`.
- **KMA 시간 경계**: 자정 직후 `getVilageFcst`는 전날 2300 base를 사용해야 함. `latest_vilage_base()`가 처리.
- **`PTY` 코드 차이**: 실황(`getUltraSrtNcst`)과 예보(`getVilageFcst`)에서 코드 의미가 다름.
- **APIHub 텍스트 응답**: APIHub endpoint는 JSON을 반환한다고 가정하면 안 됨. `response_kind`로 확인.
- **data.go.kr/APIHub 인증 분리**: 같은 operation이라도 `serviceKey` vs `authKey`가 다름. 두 gateway를 섞지 않는다.

## 작업 후 의무사항

1. `docs/journal.md`에 항목 추가 (날짜·요약·관련 파일·결정·다음 작업)
2. 본 `docs/resume.md`의 진척도 토글 갱신
3. 변경된 결정이 있다면 `docs/decisions.md`에 ADR 추가
4. 사용자 가시 변경이면 `CHANGELOG.md` 갱신
5. `pytest` / `ruff check .` / `mypy src/kma` 통과 확인
