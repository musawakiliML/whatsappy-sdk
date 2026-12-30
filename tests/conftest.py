import os
import pytest

@pytest.fixture
def isolated_env(tmp_path, monkeypatch):
    """Isolate configuration test from the real environment variables."""

    monkeypatch.chdir(tmp_path)

    for key in list(os.environ):
        if key.upper().startswith("WHATSAPP_"):
            monkeypatch.delenv(key, raising=False)

    return tmp_path


@pytest.fixture
def valid_env(isolated_env):
    """Create a temporary .env file with valid configuration values."""

    env_file = isolated_env / ".env"

    env_file.write_text(
        "WHATSAPP_ACCESS_TOKEN=Bearer test_access_token\n"
        "WHATSAPP_VERIFY_TOKEN=test_verify_token\n"
        "WHATSAPP_PHONE_NUMBER_ID=1234567890\n"
        "WHATSAPP_APP_SECRET=test_app_secret\n",
        encoding="utf-8",
    )

    return env_file
