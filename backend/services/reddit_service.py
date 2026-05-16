import os
import praw
import logging
from datetime import datetime
from typing import Dict, Any

logger = logging.getLogger(__name__)

class RedditService:
    @staticmethod
    def send_reddit_post(title: str, content: str) -> Dict[str, Any]:
        """
        Publishes an AI-generated post to a specified subreddit.
        """
        try:
            reddit = praw.Reddit(
                client_id=os.getenv("REDDIT_CLIENT_ID"),
                client_secret=os.getenv("REDDIT_SECRET"),
                username=os.getenv("REDDIT_USERNAME"),
                password=os.getenv("REDDIT_PASSWORD"),
                user_agent=os.getenv("REDDIT_USER_AGENT", "PulseWireAI-Agent/1.0")
            )

            subreddit_name = os.getenv("REDDIT_SUBREDDIT", "test")
            subreddit = reddit.subreddit(subreddit_name)

            submission = subreddit.submit(title, selftext=content)

            logger.info(f"Reddit post published successfully to r/{subreddit_name}")
            return {
                "platform": "reddit",
                "status": "success",
                "message_id": str(submission.id),
                "timestamp": datetime.utcnow().isoformat()
            }

        except Exception as e:
            logger.error(f"Reddit service exception: {str(e)}")
            return {"platform": "reddit", "status": "failed", "error": str(e)}
