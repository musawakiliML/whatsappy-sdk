"""Test the configuration classes."""

import pytest

from pydantic import ValidationError
from whatsappy.config import WhatsAppConfig, WebhookConfig
from whatsappy.constants import (
    DEFAULT_GRAPH_API_VERSION,
    DEFAULT_TIMEOUT,
    DEFAULT_BASE_URL,
)


def test_load_config_from_env(valid_env):
    """Test loading configuration from a valid .env file."""

    # Load WhatsAppConfig
    whatsapp_config = WhatsAppConfig()

    assert whatsapp_config.access_token.get_secret_value() == "Bearer test_access_token"
    assert whatsapp_config.phone_number_id == "1234567890"

    # Load WebhookConfig
    webhook_config = WebhookConfig()

    assert webhook_config.verify_token.get_secret_value() == "test_verify_token"
    assert webhook_config.app_secret.get_secret_value() == "test_app_secret"


def test_default_config_values(valid_env):
    """Test the default values of the configuration classes."""

    whatsapp_config = WhatsAppConfig()

    assert whatsapp_config.api_version == DEFAULT_GRAPH_API_VERSION
    assert whatsapp_config.timeout == DEFAULT_TIMEOUT
    assert whatsapp_config.base_url == f"{DEFAULT_BASE_URL}/{DEFAULT_GRAPH_API_VERSION}"


def test_environment_variable_precedence(valid_env, monkeypatch):
    """Test that environment variables take precedence over .env file values."""

    # Override the access token using an environment variable
    monkeypatch.setenv("WHATSAPP_ACCESS_TOKEN", "environment-test-token")

    whatsapp_config = WhatsAppConfig()

    assert whatsapp_config.access_token.get_secret_value() == "environment-test-token"


def test_missing_credentials(isolated_env):
    """Test that missing required credentials raise a ValidationError."""
    with pytest.raises(ValidationError):
        WhatsAppConfig()

    with pytest.raises(ValidationError):
        WebhookConfig()


@pytest.mark.parametrize(
    "key, value",
    [
        ("WHATSAPP_ACCESS_TOKEN", ""),
        ("WHATSAPP_PHONE_NUMBER_ID", "invalid"),
        # ("WHATSAPP_API_VERSION", "latest"),
        ("WHATSAPP_TIMEOUT", "0"),
        ("WHATSAPP_TIMEOUT", "-10"),
    ],
)
def test_invalid_config(valid_env, monkeypatch, key, value):
    """Test that invalid configuration values raise a ValidationError."""
    monkeypatch.setenv(key, value)

    with pytest.raises(ValidationError):
        WhatsAppConfig()


def test_access_token_is_secret(valid_env):
    """Test that the access token is treated as a secret."""

    whatsapp_config = WhatsAppConfig()

    assert "fake-test-token" not in repr(whatsapp_config)
    assert "fake-test-token" not in str(whatsapp_config)


def test_config_is_frozen(valid_env):
    """Test that the configuration classes are immutable (frozen)."""

    whatsapp_config = WhatsAppConfig()

    with pytest.raises(ValidationError):
        whatsapp_config.timeout = 60.0
