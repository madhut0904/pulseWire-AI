import logging
import asyncio
from datetime import datetime
from typing import List, Dict, Any
from database.mongodb import get_database
from models.schemas import Post
from .telegram_service import TelegramService
from .discord_service import DiscordService
from .reddit_service import RedditService
from .retry_service import RetryService

logger = logging.getLogger(__name__)

class PublishingService:
    @staticmethod
    async def publish_to_all_platforms(workflow_id: str, article_id: str, title: str, content: str) -> List[Dict[str, Any]]:
        """
        Orchestrates publishing across all supported platforms.
        """
        results = []
        db = await get_database()

        # Define publishing tasks
        platforms = [
            {
                "name": "telegram",
                "func": TelegramService.send_telegram_post,
                "args": (f"🚨 **Breaking News: {title}**\n\n{content[:300]}...\n\nRead more at PulseWire AI",)
            },
            {
                "name": "discord",
                "func": DiscordService.send_discord_post,
                "args": (content[:1000],) # Discord embed description limit
            },
            {
                "name": "reddit",
                "func": RedditService.send_reddit_post,
                "args": (title, content)
            }
        ]

        for platform in platforms:
            try:
                # Run with retry logic
                publish_result = RetryService.with_retry(platform["func"], *platform["args"])
                
                # Create Post model instance
                post = Post(
                    workflow_id=workflow_id,
                    article_id=article_id,
                    platform=platform["name"],
                    content=content[:500],
                    status=publish_result["status"],
                    timestamp=datetime.utcnow()
                )

                # Store in MongoDB
                await db["posts"].insert_one(post.model_dump())
                results.append(post.model_dump())
                
                logger.info(f"Published to {platform['name']}: {publish_result['status']}")

            except Exception as e:
                error_res = {
                    "platform": platform["name"],
                    "status": "failed",
                    "error": str(e),
                    "workflow_id": workflow_id,
                    "timestamp": datetime.utcnow().isoformat()
                }
                await db["posts"].insert_one(error_res)
                results.append(error_res)
                logger.error(f"Failed to publish to {platform['name']}: {str(e)}")

        return results

    @staticmethod
    async def get_all_posts():
        database = await get_database()
        cursor = database["posts"].find({}, {"_id": 0}).sort("timestamp", -1)
        return await cursor.to_list(length=100)
