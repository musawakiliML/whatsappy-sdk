# Creating The Main Client Class

from src.whatsappy.config import WhatsAppConfig
from src.whatsappy.api.messages import Messages
from src.whatsappy.transport.async_transport import AsyncTransport
from src.whatsappy.transport.sync_transport import SyncTransport


class WhatsApp:
    """Main class for the WhatsApp API client."""

    def __init__(self):
        # Initialize the WhatsApp client with configuration settings
        self.config = WhatsAppConfig()
        self.base_url = self.config.whatsapp_url
        self.token = self.config.whatsapp_token
        self.verify_token = self.config.whatsapp_verify_token
        self.phone_number_id = self.config.phone_number_id
        self.api_version = self.config.api_version
        self.timeout = self.config.timeout
        self.debug = self.config.debug

        # Additional setup can be done here, such as initializing HTTP clients, logging, etc.
        self.sync_transport = SyncTransport()
        self.async_transport = AsyncTransport()
        self.messages = Messages()
