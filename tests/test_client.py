import httpx
import pytest

from whatsappy.client import WhatsAppClient
from whatsappy.constants import (
    DEFAULT_BASE_URL,
    DEFAULT_GRAPH_API_VERSION,
)

from whatsappy.exceptions import (
    APIError,
    AuthenticationError,
    RateLimitError,
    NetworkError,
)
def test_request_construction(valid_env):

    def handler(request):
        expected_url = (
            f"{DEFAULT_BASE_URL.rstrip('/')}/"
            f"{DEFAULT_GRAPH_API_VERSION}/"
            "123456789/messages"
        )

        assert str(request.url) == expected_url
        assert request.method == "POST"

        assert request.headers["Authorization"] == (
            "Bearer test_access_token"
        )

        return httpx.Response(
            status_code=200,
            json={
                "messages": [{"id": "wamid.test"}]
            },
        )

    transport = httpx.MockTransport(handler)

    with WhatsAppClient(transport=transport) as client:

        response = client._request(
            "POST",
            "123456789/messages",
            json={"messaging_product": "whatsapp"},
        )

    assert response.status_code == 200
    assert response.json()["messages"][0]["id"] == "wamid.test"

def test_client_context_manager(valid_env):

    with WhatsAppClient() as client:
        assert not client._http.is_closed

    assert client._http.is_closed

@pytest.mark.parametrize(
    "status_code, expected_error",
    [
        (400, APIError),
        (401, AuthenticationError),
        (429, RateLimitError),
        (500, APIError),
    ],
)
def test_http_errors(
    valid_env,
    status_code,
    expected_error,
):

    def handler(request):
        return httpx.Response(status_code)

    transport = httpx.MockTransport(handler)

    with WhatsAppClient(transport=transport) as client:

        with pytest.raises(expected_error) as exc:

            client._request(
                "POST",
                "123456789/messages",
            )

        assert type(exc.value) is expected_error
        assert exc.value.status_code == status_code

def test_network_timeout(valid_env):

    def handler(request):
        raise httpx.ReadTimeout(
            "Simulated timeout",
            request=request,
        )

    transport = httpx.MockTransport(handler)

    with WhatsAppClient(transport=transport) as client:

        with pytest.raises(NetworkError):
            client._request(
                "POST",
                "123456789/messages",
            )

@pytest.mark.parametrize(
    "status_code, code, expected_error",
    [
        (400, 190, AuthenticationError),
        (400, 0, AuthenticationError),
        (400, 4, RateLimitError),
        (400, 80007, RateLimitError),
        (400, 130429, RateLimitError),
        (400, 131056, RateLimitError),
        (400, 100, APIError),
        (400, 999999, APIError),
        (429, 131048, APIError),
    ],
)
def test_meta_error_codes(
    valid_env,
    status_code,
    code,
    expected_error,
):
    def handler(request):
        return httpx.Response(
            status_code,
            json={"error": {"code": code}},
        )

    transport = httpx.MockTransport(handler)

    with WhatsAppClient(transport=transport) as client:

        with pytest.raises(expected_error) as exc:
            client._request("POST", "123456789/messages")

        assert type(exc.value) is expected_error
        assert exc.value.code == code

def test_api_error_metadata(valid_env):

    def handler(request):
        return httpx.Response(
            400,
            headers={"Retry-After": "60"},
            json={
                "error": {
                    "code": 130429,
                    "fbtrace_id": "test-trace-id",
                    "error_data": {
                        "details": "Throughput limit reached"
                    },
                }
            },
        )

    transport = httpx.MockTransport(handler)

    with WhatsAppClient(transport=transport) as client:

        with pytest.raises(RateLimitError) as exc:
            client._request("POST", "123456789/messages")

        error = exc.value

        assert error.code == 130429
        assert error.trace_id == "test-trace-id"
        assert error.retry_after == "60"
        assert error.details == "Throughput limit reached"

def test_non_json_api_error(valid_env):

    def handler(request):
        return httpx.Response(
            502,
            text="<html>Bad Gateway</html>",
        )

    transport = httpx.MockTransport(handler)

    with WhatsAppClient(transport=transport) as client:

        with pytest.raises(APIError) as exc:
            client._request("POST", "123456789/messages")

        assert exc.value.status_code == 502
        assert exc.value.code is None