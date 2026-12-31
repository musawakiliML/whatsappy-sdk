# Installation

## Requirements

- Python 3.11 or newer, below Python 4.
- A Meta developer app with WhatsApp Cloud API configured.
- A phone number ID, a valid access token and an eligible recipient.

Create a virtual environment for your project:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
```

On Windows PowerShell use `.venv\Scripts\Activate.ps1`.

Once v0.1.0 is published on PyPI:

```bash
python -m pip install whatsappy-sdk==0.1.0
```

The distribution name is `whatsappy-sdk`, while the Python import namespace is `whatsappy`.

## From source

```bash
git clone https://github.com/musawakiliML/whatsappy-sdk.git
cd whatsappy-sdk
poetry install --with dev
```

Next, [configure your credentials](configuration.md).
