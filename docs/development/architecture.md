# Architecture

The SDK separates configuration, request transport, resource operations and response models.

```text
Application
    |
    v
WhatsAppClient ---- WhatsAppConfig (.env / environment)
    |
    v
MessageResourceAPI.send_text()
    |
    v
WhatsAppClient._request() ---- HTTPX ---- Meta Graph API
    |
    v
SendMessageResponse / SDK exception
```

## Where the code lives

| Path under src/whatsappy | Responsibility |
| --- | --- |
| `config.py` | Environment settings and separate webhook settings model. |
| `constants.py` | Default Graph API URL, version and timeout. |
| `client.py` | Client lifecycle, HTTP configuration and API error mapping. |
| `api/messages.py` | Input checks, request payloads and message operations. |
| `models/message.py` | Validated response objects. |
| `exceptions.py` | SDK exception hierarchy. |
| `version.py` | SDK version constant. |

The transport, services and utils directories leave room for evolution; the synchronous implementation currently lives in client.py.

## Design choices

- A configuration object centralizes credentials and exposes secrets only when the authorization header is assembled.
- The client owns HTTP resources and error handling; resource classes focus on operations.
- Pydantic validates external responses at the boundary.
- Injecting an HTTPX transport makes the client testable without making real requests.

Future features should preserve these boundaries rather than introducing unnecessary abstractions.
