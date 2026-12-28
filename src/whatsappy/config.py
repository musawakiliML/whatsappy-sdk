from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from .constants import DEFAULT_GRAPH_API_VERSION, DEFAULT_TIMEOUT, DEFAULT_BASE_URL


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

    api_version: str = DEFAULT_GRAPH_API_VERSION
    debug: bool = False
    phone_number_id: str = Field(validation_alias="phone_number_id")
    timeout: float = DEFAULT_TIMEOUT
    whatsapp_url: str = DEFAULT_BASE_URL
    whatsapp_token: str = Field(validation_alias="whatsapp_token")
    whatsapp_verify_token: str = Field(validation_alias="whatsapp_verify_token")

    model_config = SettingsConfigDict(
        frozen=True, env_file=(".env", ".env.prod"), env_file_encoding="utf-8"
    )
