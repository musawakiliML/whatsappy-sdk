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