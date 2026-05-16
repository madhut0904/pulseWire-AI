from datetime import datetime
from models.schemas import Workflow
from database.mongodb import get_database

class WorkflowService:
    @staticmethod
    async def create_workflow(title: str, source: str, url: str):
        database = await get_database()
        workflow = Workflow(title=title, source=source, url=url)
        await database["workflows"].insert_one(workflow.model_dump())
        return workflow

    @staticmethod
    async def update_status(workflow_id: str, status: str, agent: str = None, last_step: str = None, progress: int = None):
        database = await get_database()
        update_data = {"status": status}
        if agent: update_data["current_agent"] = agent
        if last_step: update_data["last_step"] = last_step
        if progress is not None: update_data["progress"] = progress
        if status == "completed": update_data["completed_at"] = datetime.utcnow()
        
        await database["workflows"].update_one({"id": workflow_id}, {"$set": update_data})

    @staticmethod
    async def get_all():
        database = await get_database()
        cursor = database["workflows"].find({}, {"_id": 0}).sort("created_at", -1)
        return await cursor.to_list(length=100)

    @staticmethod
    async def get_by_id(workflow_id: str):
        database = await get_database()
        return await database["workflows"].find_one({"id": workflow_id}, {"_id": 0})
