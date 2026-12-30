"""HTTP Client for WhatsApp API"""

# import os
# import re
from typing import TypeVar

#
# import httpx
# from isort import settings
from pydantic import BaseModel

from .config import WhatsAppConfig
# from api.messages import Messages
# from models.message import ReadResponse, SendResponse
# from exceptions import APIError, ProtocolError, TransportError

# from transport.async_transport import AsyncTransport
# from transport.sync_transport import SyncTransport

# Define a generic type variable for response models
T = TypeVar("T", bound=BaseModel)

# Helper Functions


def _environment() -> WhatsAppConfig:
    """
    Load environment variables and return a WhatsAppConfig instance.

    Returns:
        WhatsAppConfig: An instance of WhatsAppConfig with loaded environment variables.
    """
    return WhatsAppConfig()


# # Creating The Main Client Class
# class WhatsApp:
#     """Main class for the WhatsApp API client."""
#
#     def __init__(self):
#         # Initialize the WhatsApp client with configuration settings
#         self.config = WhatsAppConfig()
#         self.base_url = self.config.whatsapp_url
#         self.token = self.config.whatsapp_token
#         self.verify_token = self.config.whatsapp_verify_token
#         self.phone_number_id = self.config.phone_number_id
#         self.api_version = self.config.api_version
#         self.timeout = self.config.timeout
#         self.debug = self.config.debug
#
#         # Additional setup can be done here, such as initializing HTTP clients, logging, etc.
#         self.sync_transport = SyncTransport()
#         self.async_transport = AsyncTransport()
#         self.messages = Messages()
