"""HTTP Client for WhatsApp API"""

import httpx

from .config import WhatsAppConfig
from .constants import DEFAULT_BASE_URL


class WhatsAppClient:
    """Synchronous HTTP Client for WhatsApp API"""

    def __init__(
        self,
        *,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        """Initialize WhatsAppClient with configuration and HTTP client"""

        self._config = WhatsAppConfig()

        base_url = f"{DEFAULT_BASE_URL}/{self._config.api_version}/"

        self._http = httpx.Client(
            base_url=base_url,
            headers={
                "Authorization": (
                    f"Bearer {self._config.access_token.get_secret_value()}"
                ),
            },
            timeout=self._config.timeout,
            follow_redirects=False,
            transport=transport,
        )

    def close(self) -> None:
        """Close the HTTP client"""
        self._http.close()

    def __enter__(self) -> "WhatsAppClient":
        """Enter the context manager"""
        return self

    def __exit__(self, *exc: object) -> None:
        """Exit the context manager and close the HTTP client"""
        self.close()
