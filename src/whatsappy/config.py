from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from .constants import DEFAULT_GRAPH_API_VERSION, DEFAULT_TIMEOUT, DEFAULT_BASE_URL


class WhatsAppConfig(BaseSettings):
    """
    Configure Environment Variables for initializing WhatsApp Cloud API client

    Whatsapp_access_token: str
    Whatsapp_url: str
    Timeout: float
    Phone_number_id: str
    Api_Version: str

    Return: WhatsAppConfig instance
    """

    api_version: str = Field(default=DEFAULT_GRAPH_API_VERSION)
    phone_number_id: str = Field(
        pattern=r"^[0-9]+$",
    )
    timeout: float = Field(default=DEFAULT_TIMEOUT, gt=0)
    base_url: str = Field(
        default=f"{DEFAULT_BASE_URL}/{DEFAULT_GRAPH_API_VERSION}",
    )
    access_token: SecretStr = Field(min_length=1)

    model_config = SettingsConfigDict(
        frozen=True,
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="WHATSAPP_",
        hide_input_in_errors=True,
        extra="ignore",
    )


class WebhookConfig(BaseSettings):
    """Configure Environment Variables for initializing WhatsApp Webhook

    Whatsapp_token_verify: str
    Whatsapp_app_secret: str

    Return: WebhookConfig instance
    """

    verify_token: SecretStr = Field(min_length=1)
    app_secret: SecretStr = Field(min_length=1)

    model_config = SettingsConfigDict(
        frozen=True,
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="WHATSAPP_",
        hide_input_in_errors=True,
        extra="ignore",
    )
