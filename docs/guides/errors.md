# Error handling

All SDK-specific exceptions inherit from `WhatsAppError`. Configuration validation is an exception to this rule: Pydantic raises its own `ValidationError`.

| Exception | Meaning |
| --- | --- |
| `RequestValidationError` | Invalid request arguments or endpoint. |
| `AuthenticationError` | Recognized Meta authentication error; subclass of APIError. |
| `RateLimitError` | Recognized rate limit; subclass of APIError. |
| `APIError` | Other unsuccessful API response. |
| `NetworkError` | HTTPX request error; submission status may be unknown. |
| `ProtocolError` | Successful HTTP response does not match the expected message model. |

```python
from pydantic import ValidationError
from whatsappy.client import WhatsAppClient
from whatsappy.exceptions import (
    AuthenticationError,
    RateLimitError,
    NetworkError,
    WhatsAppError,
)

try:
    with WhatsAppClient() as client:
        response = client.messages.send_text(
            to="+64210000000",
            body="Hello!",
        )
        print(response.message_id)
except ValidationError:
    print("Check client configuration.")
except AuthenticationError:
    print("Check Meta permissions and credentials.")
except RateLimitError as exc:
    print("Rate limited; Retry-After:", exc.retry_after)
except NetworkError:
    print("Submission status unknown; investigate before retrying.")
except WhatsAppError as exc:
    print("SDK error:", exc)
```

`APIError` exposes `status_code`, `code`, `subcode`, `trace_id`, `retry_after` and `details`. Optional fields can be None. Treat error details as potentially sensitive.

The SDK does not automatically retry. Retrying a text-message request after a network error can send a duplicate if Meta accepted the original request.

TransportError, WebhookError and VerificationError are defined in the exception module, but the current send path does not raise them.
