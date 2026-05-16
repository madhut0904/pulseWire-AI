import os
import requests
import logging
from datetime import datetime
from typing import Dict, Any

logger = logging.getLogger(__name__)

class DiscordService:
    @staticmethod
    def send_discord_post(content: str) -> Dict[str, Any]:
        """
        Sends a Discord announcement via Webhook.
        """
        webhook_url = os.getenv("DISCORD_WEBHOOK_URL")

        if not webhook_url:
            logger.error("Discord webhook URL not found in environment variables.")
            return {"platform": "discord", "status": "failed", "error": "Webhook URL missing"}

        # Creating a styled embed for Discord
        payload = {
            "username": "PulseWire AI",
            "avatar_url": "https://pulsewire.ai/logo.png",
            "embeds": [
                {
                    "title": "🚨 PulseWire News Alert",
                    "description": content,
                    "color": 15158332,  # Red for breaking news
                    "timestamp": datetime.utcnow().isoformat(),
                    "footer": {
                        "text": "Autonomous Journalism by PulseWire AI"
                    }
                }
            ]
        }

        try:
            response = requests.post(webhook_url, json=payload, timeout=10)
            
            if response.status_code in [200, 204]:
                logger.info("Discord post published successfully.")
                return {
                    "platform": "discord",
                    "status": "success",
                    "message_id": "webhook_event",
                    "timestamp": datetime.utcnow().isoformat()
                }
            else:
                logger.error(f"Discord Webhook failed with status {response.status_code}")
                return {"platform": "discord", "status": "failed", "error": f"Status {response.status_code}"}

        except Exception as e:
            logger.error(f"Discord service exception: {str(e)}")
            return {"platform": "discord", "status": "failed", "error": str(e)}
