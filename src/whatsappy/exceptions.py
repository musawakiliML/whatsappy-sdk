class WhatsAppError(Exception):
    """Base Exception for Whatsappy"""


class AuthenticationError(WhatsAppError):
    """Authentication Failed"""


class ValidationError(WhatsAppError):
    """Invalid Request"""


class APIError(WhatsAppError):
    """Meta API Returned an Error"""


class RateLimitError(APIError):
    """Rate Limit Exceeded"""


class NetworkError(WhatsAppError):
    """Network Communication Failed"""
