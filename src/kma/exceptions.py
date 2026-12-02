"""`kma` 예외 계층."""

from __future__ import annotations

from typing import Literal

FailureKind = Literal[
    "auth",
    "server",
    "quota",
    "request",
    "parse",
    "network",
    "rate_limit",
]


class KmaError(Exception):
    """모든 `kma` 예외의 기본 클래스."""

    def __init__(
        self,
        message: str = "",
        *,
        provider: str | None = None,
        endpoint: str | None = None,
        status_code: int | None = None,
        result_code: str | None = None,
        failure_kind: FailureKind | None = None,
        retryable: bool | None = None,
    ) -> None:
        super().__init__(message)
        self.provider = provider
        self.endpoint = endpoint
        self.status_code = status_code
        self.result_code = result_code
        self.failure_kind = failure_kind
        self.retryable = retryable

    @property
    def metadata(self) -> dict[str, object]:
        """비어 있지 않은 구조화 오류 metadata를 반환합니다."""

        values: dict[str, object | None] = {
            "provider": self.provider,
            "endpoint": self.endpoint,
            "status_code": self.status_code,
            "result_code": self.result_code,
            "failure_kind": self.failure_kind,
            "retryable": self.retryable,
        }
        return {key: value for key, value in values.items() if value is not None}


class KmaAuthError(KmaError):
    """인증키가 잘못되었거나 만료되었거나 권한이 없을 때 발생합니다."""


class KmaRequestError(KmaError):
    """요청이 잘못되었거나 API가 요청을 거부했을 때 발생합니다."""


class KmaServerError(KmaError):
    """API가 일시적인 서버 측 실패를 반환했을 때 발생합니다."""


class KmaParseError(KmaError):
    """API 응답을 기대한 구조로 파싱할 수 없을 때 발생합니다."""


class KmaValidationError(KmaError):
    """grid 좌표, 날짜/시간 형식, dataset/operation 등 잘못된 입력값을 전달했을 때 발생합니다."""


class KmaSchemaDriftError(KmaParseError):
    """원천이 보내던 필드가 응답의 모든 행에서 통째로 사라졌을 때 발생합니다(형식 변경).

    값이 빈 것(``""``/null)은 정상 결측이고, 키 자체가 한 행에도 없을 때만 형식
    변경으로 본다. 메시지·속성에는 키 이름만 담고 값은 담지 않는다. 재시도해도
    같은 결과이므로 ``retryable=False``다.
    """

    def __init__(
        self,
        endpoint: str,
        missing_fields: tuple[tuple[str, tuple[str, ...]], ...],
        unexpected_keys: tuple[str, ...] = (),
        *,
        provider: str = "data.go.kr",
    ) -> None:
        missing = ", ".join(f"{field}({'|'.join(aliases)})" for field, aliases in missing_fields)
        message = (
            f"KMA {endpoint} 응답 형식 변경 의심: 모든 행에 없음(키 또는 category 코드) — {missing}"
        )
        if unexpected_keys:
            message += f"; 처음 보는 키: {', '.join(unexpected_keys)}"
        super().__init__(
            message,
            provider=provider,
            endpoint=endpoint,
            failure_kind="parse",
            retryable=False,
        )
        self.missing_fields = missing_fields
        self.unexpected_keys = unexpected_keys


class KmaSchemaDriftWarning(UserWarning):
    """``schema_drift="warn"``일 때 형식 변경을 예외 대신 경고로 알립니다."""
