import json

import httpx
import pytest

from whatsappy.client import WhatsAppClient
from whatsappy.models.message import SendMessageResponse
from whatsappy.exceptions import (
    ProtocolError,
    RequestValidationError,
)


def test_send_text_message(valid_env):

    def handler(request):
        payload = json.loads(request.content)

        assert request.method == "POST"
        assert request.url.path.endswith("/1234567890/messages")

        assert payload == {
            "messaging_product": "whatsapp",
            "recipient_type": "individual",
            "to": "64210000000",
            "type": "text",
            "text": {
                "body": "Hello from Whatsappy!",
                "preview_url": False,
            },
        }

        return httpx.Response(
            200,
            json={
                "messages": [{"id": "wamid.test"}]
            },
        )

    transport = httpx.MockTransport(handler)

    with WhatsAppClient(transport=transport) as client:

        response = client.messages.send_text(
            to="+64210000000",
            body="Hello from Whatsappy!",
        )

    assert isinstance(response, SendMessageResponse)
    assert response.message_id == "wamid.test"

@pytest.mark.parametrize(
    "recipient, body",
    [
        ("invalid", "Hello"),
        ("", "Hello"),
        ("64210000000", ""),
        ("64210000000", "   "),
        ("64210000000", "x" * 4097),
    ],
)
def test_invalid_text_message(valid_env, recipient, body):

    def handler(request):
        pytest.fail("Invalid messages must not trigger HTTP requests")

    transport = httpx.MockTransport(handler)

    with WhatsAppClient(transport=transport) as client:

        with pytest.raises(RequestValidationError):
            client.messages.send_text(
                to=recipient,
                body=body,

            )

@pytest.mark.parametrize(
    "response_body",
    [
        b"Invalid JSON",
        b'{"messages": []}',
        b'{"messages": [{}]}',
    ],
)
def test_invalid_message_response(valid_env, response_body):

    def handler(request):
        return httpx.Response(
            200,
            content=response_body,
        )

    transport = httpx.MockTransport(handler)

    with WhatsAppClient(transport=transport) as client:

        with pytest.raises(ProtocolError):
            client.messages.send_text(
                to="64210000000",
                body="Hello",
            )