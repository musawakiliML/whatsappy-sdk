"""HTTP Client for WhatsApp API"""

import httpx

from typing import Any

from .config import WhatsAppConfig
from .constants import DEFAULT_BASE_URL

from .exceptions import (
    APIError,
    AuthenticationError,
    RateLimitError,
    RequestValidationError,
    NetworkError,
)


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

    def _request(
        self,
        method: str,
        endpoint: str,
        *,
        json: dict[str, Any] | None = None,
    ) -> httpx.Response:
        """Execute an HTTP request to the WhatsApp API and handle errors"""

        url = httpx.URL(endpoint)

        if not endpoint or endpoint.startswith("/") or url.scheme or url.host:
            raise RequestValidationError("Expected a relative Graph API Endpoint")

        try:
            response = self._http.request(
                method=method,
                url=endpoint,
                json=json,
            )
        except httpx.RequestError:
            raise NetworkError(
                "Whatsapp request failed;delivery status may be ambiguous."
            ) from None

        if not response.is_success:
            error_type = {
                401: AuthenticationError,
                429: RateLimitError,
            }.get(response.status_code, APIError)

            raise error_type(
                status_code=response.status_code,
                retry_after=response.headers.get("Retry-After"),
            )

        return response

    # Context manager methods for resource management

    def close(self) -> None:
        """Close the HTTP client"""
        self._http.close()

    def __enter__(self) -> "WhatsAppClient":
        """Enter the context manager"""
        return self

    def __exit__(self, *exc: object) -> None:
        """Exit the context manager and close the HTTP client"""
        self.close()
