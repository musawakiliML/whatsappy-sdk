# WhatsAppy SDK

**Build WhatsApp applications, not HTTP requests.**

A lightweight, typed Python toolkit for building applications on top of the Meta WhatsApp Cloud API. Start with a single text message and build from there.

```python
from whatsappy.client import WhatsAppClient

with WhatsAppClient() as client:
    result = client.messages.send_text(
        to="+64210000000",
        body="Hello from WhatsAppy!",
    )
    print(result.message_id)
```

## Start here

- [Installation](getting-started/installation.md) — install the package.
- [Configuration](getting-started/configuration.md) — set up your Meta credentials safely.
- [Quickstart](getting-started/quickstart.md) — send your first message.
- [API reference](reference/api.md) — explore the public methods and models.

## Release scope

Version 0.1.0 supports synchronous text-message submission, validation, typed message IDs and structured errors. It does not yet implement inbound webhook processing, media, templates or async messaging.

WhatsAppy is an independent open-source project maintained by Musa Adamu Wakili.
