# Send your first message

After [installation](installation.md) and [configuration](configuration.md), create a file called `send_message.py`:

```python
from whatsappy import WhatsAppClient

with WhatsAppClient() as client:
    response = client.messages.send_text(
        to="+64210000000",  # Replace with your eligible recipient.
        body="Hello from WhatsAppy!",
    )
    print(response.message_id)
```

Run from the directory containing your .env file:

```bash
python send_message.py
```

If using the repository's Poetry environment, run `poetry run python send_message.py` instead.

A successful request returns a `SendMessageResponse` with an ID such as `wamid.example`. The ID proves submission was accepted, not delivery. Check the recipient's phone to confirm actual delivery during a manual smoke test.

Meta may require an approved template to initiate a conversation outside the customer service window. For the test sender, follow your Meta dashboard's recipient and messaging rules. Template submission is not included in this release.

The context manager closes the underlying HTTP client when the block exits. If something goes wrong, see [error handling](../guides/errors.md).
