import logging
import africastalking
from config.settings import Config

logger = logging.getLogger(__name__)

class SMSClient:
    def __init__(self):
        self.enabled = bool(Config.AT_API_KEY)
        if self.enabled:
            africastalking.initialize(Config.AT_USERNAME, Config.AT_API_KEY)
            self.sms = africastalking.SMS

    def send_sms(self, recipient: str, message: str) -> bool:
        if not self.enabled:
            logger.info(f"[SANDBOX MOCK SMS -> {recipient}]: {message}")
            return True
        try:
            self.sms.send(message, [recipient])
            return True
        except Exception as e:
            logger.error(f"SMS failed to {recipient}: {e}")
            return False
