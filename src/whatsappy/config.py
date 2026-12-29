from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from constants import DEFAULT_GRAPH_API_VERSION, DEFAULT_TIMEOUT, DEFAULT_BASE_URL


class WhatsAppConfig(BaseSettings):
    """
    Configure Environment Variables for initializing the whatsapp client

    Whatsapp_token: str
    Whatsapp_url: str
    Whatsapp_token_verify: str
    Phone_number_id: str
    DEBUG: BOOL
    API_VERSION: STR

    Return: WhatsAppConfig instance
    """

    api_version: str = Field(
        default=DEFAULT_GRAPH_API_VERSION,
        validation_alias="API_VERSION",
    )
    debug: bool = Field(default=False, validation_alias="DEBUG")
    phone_number_id: str = Field(validation_alias="PHONE_NUMBER_ID")
    timeout: float = Field(default=DEFAULT_TIMEOUT, validation_alias="TIMEOUT")
    whatsapp_url: str = Field(
        default=f"{DEFAULT_BASE_URL}{DEFAULT_GRAPH_API_VERSION}",
        validation_alias="WHATSAPP_URL",
    )
    whatsapp_token: str = Field(validation_alias="WHATSAPP_TOKEN")
    whatsapp_verify_token: str = Field(validation_alias="WHATSAPP_VERIFY_TOKEN")

    model_config = SettingsConfigDict(frozen=True)
