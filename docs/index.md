# WhatsAppy SDK

<p class="wa-tagline">
    Build WhatsApp applications, not HTTP requests.
</p>

A lightweight, typed Python SDK for building applications
with the Meta WhatsApp Cloud API.

[Get started](getting-started/installation.md){ .md-button .md-button--primary }
[API reference](reference/api.md){ .md-button }

<div class="wa-message">
    Hello from WhatsAppy! 👋
</div>

## Installation

```bash
pip install whatsappy-sdk
```

## Quickstart

```python
from whatsappy import WhatsAppClient

with WhatsAppClient() as client:
    result = client.messages.send_text(
        to="+64210000000",
        body="Hello from WhatsAppy! 👋",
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
