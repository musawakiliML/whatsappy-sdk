"""API Resource for WhatsApp messages operations."""

from __future__ import annotations

import re
from typing import TYPE_CHECKING

from pydantic import ValidationError

from ..exceptions import (
    ProtocolError,
    RequestValidationError
)

from ..models.message import SendMessageResponse

if TYPE_CHECKING:
    from ..client import WhatsAppClient


class MessageResourceAPI:
    """Operation sof sending WhatsApp messages via the Meta API."""

    def __init__(
        self,
        client: WhatsAppClient,
        *,
        phone_number_id: str,
    ) -> None:
        """Initialize MessageResourceAPI with a WhatsAppClient and phone number ID."""
        self._client = client
        self._endpoint = f"{phone_number_id}/messages"

    def send_text(
        self,
        to: str,
        body: str,
        *,
        preview_url: bool = False,
    ) -> SendMessageResponse:

       """Send a Text Message via the WhatsApp API."""

       # Check Phone Number Format (E.164)
       if (
           not isinstance(to, str)
           or not re.fullmatch(r"\+?[1-9][0-9]{1,14}", to)
       ):
           raise RequestValidationError(
                "Invalid 'to' phone number format. Must be in E.164 format."
                "International numbers should start with a '+' followed by the country code and subscriber number."
            )

       # Check Body Content format and length
       if (
           not isinstance(body, str)
           or not body.strip()
           or len(body) > 4096
       ):
           raise RequestValidationError(
                "Invalid 'body' content. Must be a non-empty string with a maximum length of 4096 characters."
            )

       # Check Preview URL format
       if not isinstance(preview_url, bool):
           raise RequestValidationError(
               "Invalid 'preview_url' value. Must be a boolean."
            )

       # Prepare the payload for the API request
       payload = {
           "messaging_product": "whatsapp",
           "recipient_type": "individual",
           "to": to.removeprefix("+"),
           "type": "text",
           "text": {
               "body": body,
               "preview_url": preview_url,
           },
       }

       # Send the request to the WhatsApp API using the client
       response = self._client._request(
           method="POST",
           endpoint=self._endpoint,
           json=payload,
       )

       # Parse the response and handle potential errors
       try:
           return SendMessageResponse.model_validate_json(
               response.content
           )

       except ValidationError:
           raise ProtocolError(
               "Unexpected response format from WhatsApp API."
           ) from None
