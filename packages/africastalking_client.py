import logging
from abc import ABC, abstractmethod
import africastalking
from config.settings import Config

logger = logging.getLogger(__name__)


class SMSGateway(ABC):
    """Abstract base class for SMS gateways (abstraction)."""

    @abstractmethod
    def send_sms(self, recipient: str, message: str) -> bool:
        raise NotImplementedError


class MockSMSGateway(SMSGateway):
    """Concrete mock gateway used in sandbox/offline mode (polymorphism)."""

    def send_sms(self, recipient: str, message: str) -> bool:
        logger.info(f"[SANDBOX MOCK SMS -> {recipient}]: {message}")
        return True


class AfricasTalkingGateway(SMSGateway):
    """Concrete Africa's Talking gateway (polymorphism)."""

    def __init__(self, username: str, api_key: str):
        africastalking.initialize(username, api_key)
        self.sms = africastalking.SMS

    def send_sms(self, recipient: str, message: str) -> bool:
        try:
            self.sms.send(message, [recipient])
            return True
        except Exception as e:
            logger.error(f"SMS failed to {recipient}: {e}")
            return False


class SMSClient:
    """Facade that selects the appropriate gateway at runtime (encapsulation)."""

    def __init__(self):
        self._gateway: SMSGateway = (
            AfricasTalkingGateway(Config.AT_USERNAME, Config.AT_API_KEY)
            if Config.AT_API_KEY
            else MockSMSGateway()
        )

    def send_sms(self, recipient: str, message: str) -> bool:
        return self._gateway.send_sms(recipient, message)