# Changelog

## 0.1.0 — First release

### Added

- Environment-driven client configuration.
- Synchronous WhatsApp Cloud API client with context manager support.
- Text message submission with optional URL previews.
- Message input validation and Pydantic response models.
- API, authentication, rate limit, network and protocol error handling.
- Separate webhook configuration model (webhook event handling is not implemented).
- Mock-based message tests and documentation.

### Known limitations

- No webhook server or inbound event handling.
- No media, templates, interactive messages or async API.
- No automatic retries or delivery-status tracking.
