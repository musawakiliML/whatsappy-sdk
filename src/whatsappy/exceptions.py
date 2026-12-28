class WhatsAppError(Exception):
    """Base Exception for Whatsappy"""


class AuthenticationError(WhatsAppError):
    """Authentication Failed"""


class TransportError(WhatsAppError):
    """Transport Layer Error
    The request could not be completed; delivery may be ambiguous."""


class ValidationError(WhatsAppError):
    """Invalid Request"""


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
    ):
        self.status_code = status_code
        self.code = code
        self.subcode = subcode
        self.trace_id = trace_id
        self.retry_after = retry_after

        super().__init__(
            f"Meta API Error (Request Failed): {status_code}, Code: {code}, Subcode: {subcode}, Trace ID: {trace_id}, Retry After: {retry_after}"
        )


class RateLimitError(APIError):
    """Rate Limit Exceeded"""


class WebhookError(WhatsAppError):
    """Webhook Error"""


class NetworkError(WhatsAppError):
    """Network Communication Failed"""


class VerificationError(WebhookError):
    """Verification Token Mismatch"""


class ProtocolError(WhatsAppError):
    """Meta returned an unexpected successful response."""
