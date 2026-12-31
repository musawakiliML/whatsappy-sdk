"""Custom exceptions for the Whatsappy SDK."""


class WhatsAppError(Exception):
    """Base Exception for Whatsappy"""

    pass


class RequestValidationError(WhatsAppError):
    """Raised when SDK request arguments are invalid."""

    pass


class TransportError(WhatsAppError):
    """Transport Layer Error
    The request could not be completed; delivery may be ambiguous."""

    pass


class APIError(WhatsAppError):
    """Meta API Returned an Error"""

    def __init__(
        self,
        status_code: int,
        *,
        code: int | None = None,
        subcode: int | None = None,
        trace_id: str | None = None,
        retry_after: str | None = None,
        details: str | None = None,
    ):
        self.status_code = status_code
        self.code = code
        self.subcode = subcode
        self.trace_id = trace_id
        self.retry_after = retry_after
        self.details = details

        super().__init__(
            f"WhatsApp API request failed (HTTP {status_code}, code={code})"
            # f"Meta API Error (Request Failed): {status_code}, Code: {code}, Subcode: {subcode}, Trace ID: {trace_id}, Retry After: {retry_after}"
        )


class AuthenticationError(APIError):
    """Authentication Failed"""

    pass


class RateLimitError(APIError):
    """Rate Limit Exceeded"""

    pass


class WebhookError(WhatsAppError):
    """Webhook Error"""

    pass


class NetworkError(WhatsAppError):
    """Network Communication Failed"""

    pass


class VerificationError(WebhookError):
    """Verification Token Mismatch"""

    pass


class ProtocolError(WhatsAppError):
    """Meta returned an unexpected successful response."""

    pass
