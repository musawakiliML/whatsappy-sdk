"""Wire models for outgoing responses and incoming requests from the WhatsApp API."""

from pydantic import BaseModel, ConfigDict, Field


class WireModel(BaseModel):
    """Base model for wire models to preserve the original field names from the WhatsApp API."""

    model_config = ConfigDict(extra="allow", populate_by_name=True)


class MessageReference(WireModel):
    """Model for Message Reference in the WhatsApp API."""

    id: str = Field(alias="id")


class SendResponse(WireModel):
    """Model for Send Response in the WhatsApp API."""

    messages: list[MessageReference] = Field(alias="messages")
    contact: str = Field(alias="contact")
    messaging_product: str | None = None

    @property
    def message_id(self) -> str:
        return self.messages[0].id


class ReadResponse(WireModel):
    """Model for Read response in the WhatsApp API."""

    success: bool = Field(alias="success")


class Text(WireModel):
    """Model for Text in the WhatsApp API."""

    body: str = Field(alias="body")
