class AsyncTransport:
    """
    Asynchronous transport layer for WhatsApp API.

    This class handles the asynchronous HTTP requests to the WhatsApp API, including:
    - Base URL
    - Access Token
    - Headers
    - Timeouts
    - Retries (later)
    - Error conversion
    """

    def __init__(
        self,
        base_url: str,
        access_token: str,
        headers: dict,
        timeouts: dict,
        retries: int,
    ):
        pass
