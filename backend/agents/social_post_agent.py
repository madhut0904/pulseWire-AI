from .agent_base import BaseAgent
from utils.llm_provider import llm
from typing import Dict, Any

class SocialPostAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="SocialPostAgent",
            role="Social Media Content Strategist"
        )

    async def execute(self, workflow_id: str, context: Dict[str, Any]) -> Dict[str, Any]:
        await self.log(workflow_id, "SOCIAL_POST_START", "Crafting platform-specific social media posts...")
        
        article_content = context.get("article_content")
        article_title = context.get("title")
        
        prompt = f"""
        Based on the following article, create 3 different social media posts:
        
        Article Title: {article_title}
        Article Content: {article_content}
        
        1. Telegram Post: Short, punchy, uses emojis, Markdown bold for title.
        2. Discord Announcement: Professional, includes an 'Alert' style tone.
        3. Reddit Post: engaging title and a summary that encourages discussion.
        
        Return the result as a clear separated list.
        """
        
        system_instruction = "You are a social media expert. Your goal is to maximize engagement while maintaining news integrity."
        
        result = await llm.generate_text(prompt, system_instruction)
        
        await self.log(workflow_id, "SOCIAL_POST_SUCCESS", "Social media posts generated for all platforms.")
        
        return {
            "social_posts": result,
            "agent": self.name
        }
