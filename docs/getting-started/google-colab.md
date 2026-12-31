# Using WhatsAppy in Google Colab

Google Colab lets you try WhatsAppy SDK without setting up a local Python environment. This guide walks you through installing the SDK, configuring credentials securely, and sending your first WhatsApp message.

## Prerequisites

- A Google Colab notebook.
- A Meta WhatsApp Cloud API access token.
- Your Meta sender phone number ID (not the sender's phone number).
- An eligible recipient phone number.

## 1. Install WhatsAppy SDK

Run the following in a notebook cell:

```python
%pip install whatsappy-sdk==0.1.0
```

## 2. Configure your credentials

WhatsAppy automatically reads configuration from environment variables or a .env file. You do not need to pass credentials into the client constructor.

### Method 1: Google Colab Secrets (recommended)

Open the **Secrets** panel (key icon) in the Colab sidebar. Add these secrets and enable notebook access for each.

| Secret name | Value |
| --- | --- |
| `WHATSAPP_ACCESS_TOKEN` | Your Meta access token |
| `WHATSAPP_PHONE_NUMBER_ID` | Your Meta sender phone number ID |

Load the secrets into the runtime environment:

```python
import os
from google.colab import userdata

os.environ["WHATSAPP_ACCESS_TOKEN"] = userdata.get(
    "WHATSAPP_ACCESS_TOKEN"
)
os.environ["WHATSAPP_PHONE_NUMBER_ID"] = userdata.get(
    "WHATSAPP_PHONE_NUMBER_ID"
)
```

No .env file is required. Your credentials are not embedded in the notebook source.

### Method 2: Using a .env file

If you prefer file-based configuration, install python-dotenv:

```python
%pip install python-dotenv
```

Create a .env file using hidden input prompts rather than writing credentials into a cell:

```python
from getpass import getpass
from pathlib import Path
from dotenv import set_key

env_path = Path("/content/.env")
env_path.touch(mode=0o600, exist_ok=True)
env_path.chmod(0o600)

set_key(
    str(env_path),
    "WHATSAPP_ACCESS_TOKEN",
    getpass("Enter your Meta access token: ")
)
set_key(
    str(env_path),
    "WHATSAPP_PHONE_NUMBER_ID",
    getpass("Enter your Meta sender phone number ID: ")
)
```

Explicitly load the file into your notebook runtime:

```python
from dotenv import load_dotenv

load_dotenv("/content/.env", override=True)
```

The override option intentionally replaces conflicting environment variables with the values from the file.

!!! warning "Keep credentials private"
    A .env file stores credentials in plaintext. Never share it, commit it to Git, or save it in a publicly accessible Drive folder. Do not print your secrets or include them in screenshots. Revoke and replace any exposed access token.

## 3. Send your first message

Once either configuration method is complete, run:

```python
from whatsappy import WhatsAppClient

with WhatsAppClient() as client:
    response = client.messages.send_text(
        to="YOUR_RECIPIENT_NUMBER",
        body="Hello from WhatsAppy on Google Colab!"
    )

    print(f"Message accepted: {response.message_id}")
```

Replace YOUR_RECIPIENT_NUMBER with an eligible recipient's international phone number, including the country code.

Example output:

```text
Message accepted: wamid.example
```

A returned message ID indicates that Meta accepted the submission. It does not confirm that the recipient received or read the message. Check the recipient's phone during your live test.

Meta's messaging rules still apply, including approved template requirements outside the applicable customer service window. Version 0.1.0 supports text messages, not template submission.

## 4. Troubleshooting

### Why might I need load_dotenv in a notebook?

WhatsAppy uses Pydantic Settings to load configuration. Pydantic looks for .env in the current working directory and gives existing environment variables priority over values in that file.

Colab notebooks retain runtime state between cell executions. Previously assigned environment variables may therefore override new .env values. The explicit path and override option in Method 2 help resolve this.

Create a new WhatsAppClient after updating your configuration; an existing client retains the settings it was constructed with.

### Missing or invalid credentials

- Check that the secret names match the required environment variable names exactly.
- If using Colab Secrets, enable notebook access.
- Make sure the token is valid and has the required Meta permissions.
- Confirm that the phone number ID contains digits only and is the sender's Meta ID, not its phone number.
- Restart the runtime and rerun the configuration cells if stale variables are causing conflicts.

Never print the access token when debugging.

## 5. Choosing a configuration method

| Method | Recommended for |
| --- | --- |
| Colab Secrets | Colab notebooks and shareable examples |
| .env file | File-based configuration and local development |

Both approaches keep credentials out of the client constructor. When sharing a notebook, remove sensitive outputs and any hardcoded credentials first.

## Next steps

- [Configuration](configuration.md)
- [Quickstart](quickstart.md)
- [Text messages](../guides/text-messages.md)
- [Error handling](../guides/errors.md)

For more information on configuration precedence, see the [Pydantic Settings documentation](https://docs.pydantic.dev/latest/concepts/pydantic_settings/).
