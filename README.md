# WhatsAppy SDK

**Build WhatsApp applications, not HTTP requests.**

WhatsAppy SDK is a lightweight Python SDK for the [Meta WhatsApp Cloud API](https://developers.facebook.com/docs/whatsapp/cloud-api/). It provides a typed interface for sending WhatsApp messages without having to construct HTTP requests yourself.

[Documentation (GitHub Pages)](https://musawakiliml.github.io/whatsappy-sdk/) · [Source code](https://github.com/musawakiliML/whatsappy-sdk) · [Changelog](CHANGELOG.md)

## What is available in v0.1.0?

- Environment-based configuration using Pydantic Settings.
- Synchronous HTTP client using HTTPX.
- Send text messages, with optional URL previews.
- Typed responses with a convenient message ID property.
- Input validation, API exception mapping and network error handling.

This is an early release. Receiving and processing inbound webhook events, media, templates, asynchronous requests and automatic retries are not yet implemented.

## Installation

Requires Python 3.11 or later (below Python 4). Once v0.1.0 is published on PyPI:

```bash
pip install whatsappy-sdk==0.1.0
```

## Quick start

Create a `.env` file in the working directory of your application:

```dotenv
WHATSAPP_ACCESS_TOKEN=your_meta_access_token
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_API_VERSION=v25.0
WHATSAPP_TIMEOUT=30.0
```

Keep `.env` out of version control. Use your Meta phone number **ID**, not the actual sender phone number. Use an API version supported by your Meta app.

```python
from whatsappy import WhatsAppClient

with WhatsAppClient() as client:
    response = client.messages.send_text(
        to="+64210000000",  # Replace with an authorized recipient.
        body="Hello from WhatsAppy!",
    )
    print(response.message_id)
```

The returned ID indicates that Meta accepted the submission, not that the message was delivered or read. Meta's messaging rules, including template requirements outside the applicable service window, still apply.

## Development

```bash
git clone https://github.com/musawakiliML/whatsappy-sdk.git
cd whatsappy-sdk
poetry install --with dev
poetry run pytest --cov=src/whatsappy --cov-report=term-missing
poetry run mkdocs serve
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidance.

## License

[MIT](LICENSE). Maintained by Musa Adamu Wakili. This is an independent project, not an official Meta SDK.
