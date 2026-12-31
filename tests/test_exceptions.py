import pytest

from whatsappy.exceptions import (
    WhatsAppError,
    APIError,
    AuthenticationError,
    RateLimitError,
    NetworkError,
    ProtocolError,
    RequestValidationError,
)


@pytest.mark.parametrize(
    "exception_class",
    [
        APIError,
        AuthenticationError,
        RateLimitError,
        NetworkError,
        ProtocolError,
        RequestValidationError,
    ],
)
def test_exception_inheritance(exception_class):
    assert issubclass(exception_class, WhatsAppError)


def test_api_error_attributes():
    error = APIError(
        status_code=400,
        code=100,
        subcode=123,
        trace_id="test-trace",
    )

    assert error.status_code == 400
    assert error.code == 100
    assert error.subcode == 123
    assert error.trace_id == "test-trace"


def test_api_error_message():
    error = APIError(status_code=400, code=100)

    assert "HTTP 400" in str(error)
    assert "code=100" in str(error)


def test_rate_limit_error():
    error = RateLimitError(
        status_code=429,
        retry_after="60",
    )

    assert isinstance(error, APIError)
    assert error.retry_after == "60"


def test_authentication_error():
    with pytest.raises(APIError):
        raise AuthenticationError(status_code=401)


def test_base_exception_handler():
    with pytest.raises(WhatsAppError):
        raise NetworkError("Connection failed")
