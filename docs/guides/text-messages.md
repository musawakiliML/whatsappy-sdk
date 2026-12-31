# Text messages

Use the `messages` resource on an initialized `WhatsAppClient`.

```python
from whatsappy import WhatsAppClient

with WhatsAppClient() as client:
    result = client.messages.send_text(
        to="+64210000000",
        body="Read more at https://example.com",
        preview_url=True,
    )
    print(result.message_id)
```

## Arguments

| Argument | Type | Rules |
| --- | --- | --- |
| `to` | str | International digits, optionally starting with +; 2–15 digits, first digit nonzero. The SDK removes the leading +. |
| `body` | str | Nonblank, at most 4096 characters. |
| `preview_url` | bool | Keyword-only; defaults to False. Requests a link preview. |

The phone-number check is syntactic; it does not establish that a number is valid or registered with WhatsApp.

Invalid arguments raise `RequestValidationError` before a network call is made. Meta determines whether a preview appears and whether the message can be sent.

## Response

`SendMessageResponse.messages` holds one or more `MessageReference` objects. Each contains a nonempty ID. The convenience property `message_id` returns the first ID.

```python
print(result.messages[0].id)
print(result.message_id)
```

A message ID is not a delivery receipt. Delivery/read status and inbound messages will require webhook handling in a future release.
