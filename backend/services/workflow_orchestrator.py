import asyncio
import logging
from typing import Dict, Any
from services.workflow_service import WorkflowService
from services.article_service import ArticleService
from services.publishing_service import PublishingService
from services.trace_service import TraceService
from agents.source_verifier import SourceVerifier
from agents.deep_researcher import DeepResearcher
from agents.content_genie import ContentGenie
from agents.social_post_agent import SocialPostAgent
from database.mongodb import get_database

logger = logging.getLogger(__name__)

class WorkflowOrchestrator:
    @staticmethod
    async def run_full_pipeline(workflow_id: str):
        """
        Orchestrates the entire PulseWire AI pipeline from detection to publishing.
        """
        try:
            # 1. Detection (Confirmed)
            await WorkflowService.update_status(workflow_id, "running", agent="System", last_step="Pipeline Started", progress=5)
            
            db = await get_database()
            wf = await db["workflows"].find_one({"id": workflow_id})
            context = {"title": wf["title"], "source": wf["source"], "url": wf["url"]}

            # 2. Source Verification
            await WorkflowService.update_status(workflow_id, "running", agent="SourceVerifier", last_step="Verifying sources", progress=20)
            verifier = SourceVerifier()
            v_report = await verifier.execute(workflow_id, context)
            context["verification"] = v_report

            # 3. Deep Research
            await WorkflowService.update_status(workflow_id, "running", agent="DeepResearcher", last_step="Performing deep research", progress=40)
            researcher = DeepResearcher()
            r_report = await researcher.execute(workflow_id, context)
            context["research"] = r_report.get("research_report", "No research found")

            # 4. Article Generation
            await WorkflowService.update_status(workflow_id, "running", agent="ContentGenie", last_step="Generating article", progress=60)
            genie = ContentGenie()
            content_report = await genie.execute(workflow_id, context)
            
            # Save Article
            article = await ArticleService.create({
                "workflow_id": workflow_id,
                "title": wf["title"],
                "summary": f"Autonomous intelligence briefing on {wf['title']}.",
                "content": content_report["content"],
                "sources": [wf["source"], "AI Research"]
            })
            context["article_id"] = article.id
            context["article_content"] = content_report["content"]

            # 5. Social Post Agent
            await WorkflowService.update_status(workflow_id, "running", agent="SocialPostAgent", last_step="Generating platform posts", progress=80)
            social_agent = SocialPostAgent()
            social_report = await social_agent.execute(workflow_id, context)
            context["social_posts"] = social_report["social_posts"]

            # 6. Publishing Service (Async)
            await WorkflowService.update_status(workflow_id, "running", agent="PubMaster", last_step="Initiating publishing", progress=90)
            
            # Use asyncio.create_task for fire-and-forget publishing
            asyncio.create_task(PublishingService.publish_to_all_platforms(
                workflow_id,
                article.id,
                wf["title"],
                content_report["content"]
            ))

            # Finalize
            await WorkflowService.update_status(workflow_id, "completed", progress=100, last_step="Workflow complete. Publishing in background.")
            await TraceService.log_event(workflow_id, "System", "COMPLETED", "Full autonomous pipeline executed successfully.")

        except Exception as e:
            logger.error(f"Pipeline failed: {str(e)}")
            await WorkflowService.update_status(workflow_id, "error", last_step=f"Error: {str(e)}")
            await TraceService.log_event(workflow_id, "System", "ERROR", f"Pipeline failed: {str(e)}")
