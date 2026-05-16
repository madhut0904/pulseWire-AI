import os
import requests
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class TelegramService:
    @staticmethod
    def send_telegram_post(content: str) -> Dict[str, Any]:
        """
        Sends a Telegram message using the Bot API.
        """
        token = os.getenv("TELEGRAM_BOT_TOKEN")
        chat_id = os.getenv("TELEGRAM_CHAT_ID")

        if not token or not chat_id:
            logger.error("Telegram credentials not found in environment variables.")
            return {"platform": "telegram", "status": "failed", "error": "Credentials missing"}

        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": content,
            "parse_mode": "Markdown"
        }

        try:
            response = requests.post(url, json=payload, timeout=10)
            response_data = response.json()

            if response.status_code == 200 and response_data.get("ok"):
                logger.info("Telegram post published successfully.")
                return {
                    "platform": "telegram",
                    "status": "success",
                    "message_id": str(response_data["result"]["message_id"]),
                    "timestamp": str(response_data["result"]["date"])
                }
            else:
                error_msg = response_data.get("description", "Unknown error")
                logger.error(f"Telegram API failed: {error_msg}")
                return {"platform": "telegram", "status": "failed", "error": error_msg}

        except Exception as e:
            logger.error(f"Telegram service exception: {str(e)}")
            return {"platform": "telegram", "status": "failed", "error": str(e)}
