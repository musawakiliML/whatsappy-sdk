# Configuration

The SDK reads settings automatically through `WhatsAppConfig`, a Pydantic Settings model. Your application does not pass access tokens or sender IDs to its client constructor.

Create a `.env` file in the application's current working directory:

```dotenv
WHATSAPP_ACCESS_TOKEN=your_meta_access_token
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_API_VERSION=v25.0
WHATSAPP_TIMEOUT=30.0
```

| Variable | Required? | Meaning |
| --- | --- | --- |
| `WHATSAPP_ACCESS_TOKEN` | Yes | Nonempty Meta access token. |
| `WHATSAPP_PHONE_NUMBER_ID` | Yes | Numeric Meta sender phone number identifier, not the phone number itself. |
| `WHATSAPP_API_VERSION` | No | Graph API version (current SDK default: `v25.0`). |
| `WHATSAPP_TIMEOUT` | No | Positive HTTPX timeout in seconds (default: 30.0). |

Environment variables take precedence over values in the .env file. Configuration is loaded when the client is constructed. Settings are frozen; recreate the client after changes.

The configuration model includes a base_url field, but the current client constructs its endpoint from the Graph API constant and API version; changing the field does not override the client destination.

## Credential handling

- Never commit the real `.env` file; add it to `.gitignore`.
- Commit only an example with placeholder or empty values.
- Access tokens are stored as Pydantic `SecretStr` values; this masks ordinary representations, not the secret on disk.
- In production, prefer environment variables injected by a secret manager.
- Rotate any credential that was disclosed. Never log tokens or full request headers.

Missing or invalid settings raise Pydantic's `ValidationError` during client construction.

## Webhook settings

A separate `WebhookConfig` model defines `WHATSAPP_VERIFY_TOKEN` and `WHATSAPP_APP_SECRET`. These are required only if that model is constructed. The v0.1.0 messaging client does not load them, and no webhook server, signature verification or event dispatch is implemented yet.
