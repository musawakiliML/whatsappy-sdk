# API reference

## WhatsAppClient

Import: `from whatsappy import WhatsAppClient`

```text
WhatsAppClient(*, transport: httpx.BaseTransport | None = None)
```

Creates a synchronous, authenticated HTTPX client and the messaging resource. Reads configuration from the environment. The optional transport is primarily useful for testing with `httpx.MockTransport`.

| Member | Description |
| --- | --- |
| `messages` | MessageResourceAPI instance. |
| `close()` | Closes the underlying HTTPX client. |
| Context manager | Use `with WhatsAppClient() as client:` for automatic cleanup. |

The private `_request` method is an internal implementation detail, not a stable public interface.

## MessageResourceAPI

Module: `whatsappy.api.messages`. Obtain it via `client.messages`.

```text
send_text(
    to: str,
    body: str,
    *,
    preview_url: bool = False,
) -> SendMessageResponse
```

Validates inputs and submits a POST to the configured sender's messages endpoint. See [text messages](../guides/text-messages.md) and [errors](../guides/errors.md).

## Response models

Module: `whatsappy.models.message`.

| Model | Fields and properties |
| --- | --- |
| `MessageReference` | `id: str` (nonempty). |
| `SendMessageResponse` | `messages: list[MessageReference]` (nonempty); `message_id: str` property. |

Models are Pydantic BaseModel objects and support methods such as `model_dump()`.

## Configuration

Module: `whatsappy.config`. See [configuration](../getting-started/configuration.md).

## Exceptions

Module: `whatsappy.exceptions`. See [error handling](../guides/errors.md).
