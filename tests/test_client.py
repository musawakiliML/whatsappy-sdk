import httpx

from whatsappy.client import WhatsAppClient
from whatsappy.constants import (
    DEFAULT_BASE_URL,
    DEFAULT_GRAPH_API_VERSION,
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
            "Bearer fake-test-token"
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