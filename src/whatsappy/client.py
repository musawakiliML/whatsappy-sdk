"""HTTP Client for WhatsApp API"""

import httpx

from typing import Any, NoReturn

from .config import WhatsAppConfig
from .constants import DEFAULT_BASE_URL
from .api.messages import MessageResourceAPI

from .exceptions import (
    APIError,
    AuthenticationError,
    RateLimitError,
    RequestValidationError,
    NetworkError,
)

# Internal method to handle API requests
def _raise_api_error(response: httpx.Response) -> NoReturn:
    """Translate an unsuccessful Graph API response into an SDK error. """

    try:
        payload = response.json()

    except ValueError:
        payload = {}

    error = payload.get("error") if isinstance(payload, dict) else None

    if not isinstance(error, dict):
        error = {}

    code = error.get("code")

    if type(code) is not int:
        code = None

    subcode = error.get("error_subcode")
    trace_id = error.get("fbtrace_id")

    error_data = error.get("error_data")

    details = (
        error_data.get("details")
        if isinstance(error_data, dict)
        else None
    )

    error_type: type[APIError]

    if code in {0, 190}:
        error_type = AuthenticationError

    elif code in {4, 80007, 130429, 131056}:
        error_type = RateLimitError

    elif code is None:
        error_type = {
            401: AuthenticationError,
            429: RateLimitError,
        }.get(response.status_code, APIError)

    else:
        error_type = APIError

    raise error_type(
        status_code=response.status_code,
        code=code,
        subcode=subcode if type(subcode) is int else None,
        trace_id=trace_id if isinstance(trace_id, str) else None,
        retry_after=response.headers.get("Retry-After"),
        details=details if isinstance(details, str) else None,
    )

class WhatsAppClient:
    """Synchronous HTTP Client for WhatsApp API"""

    def __init__(
        self,
        *,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        """Initialize WhatsAppClient with configuration and HTTP client"""

        self._config = WhatsAppConfig()  # type: ignore[call-arg]

        base_url = f"{DEFAULT_BASE_URL}/{self._config.api_version}/"

        # Initialize the HTTP client with the base URL, authorization header, and optional transport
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
        # Initialize API resource classes
        self.messages = MessageResourceAPI(
            client=self,
            phone_number_id=self._config.phone_number_id,
        )

    # Internal method to execute HTTP requests and handle errors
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
            _raise_api_error(response)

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
