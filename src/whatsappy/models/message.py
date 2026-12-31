"""Data Models for WhatsApp messages."""

from pydantic import BaseModel, Field


class MessageReference(BaseModel):
    """Reference to a message accepted by meta API"""

    id: str = Field(alias="id", min_length=1)


class SendMessageResponse(BaseModel):
    """Response returned after submitting a WhatsApp message to the Meta API"""

    messages: list[MessageReference] = Field(alias="messages", min_length=1)

    @property
    def message_id(self) -> str:
        """Return the first accepted message ID from the response."""

        return self.messages[0].id
