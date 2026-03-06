from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.prd import PRDProject
from app.agents.orchestrator import OrchestratorAgent

class PRDService:
    """Service for PRD generation and management"""
    
    def __init__(self):
        self.orchestrator = OrchestratorAgent()
    
    async def create_project(self, db: AsyncSession, title: str, description: str) -> PRDProject:
        """Create a new PRD project"""
        project = PRDProject(
            title=title,
            description=description,
            status="draft"
        )
        db.add(project)
        await db.flush()
        await db.refresh(project)
        return project
    
    async def generate_prd(self, db: AsyncSession, project_id: int) -> PRDProject:
        """Generate PRD using multi-agent workflow"""
        project = await db.get(PRDProject, project_id)
        if not project:
            raise ValueError(f"Project {project_id} not found")
        
        project.status = "generating"
        await db.flush()
        
        try:
            result = await self.orchestrator.generate_prd(
                title=project.title,
                description=project.description
            )
            
            project.prd_content = result["prd_draft"]
            project.progress = result["progress"]
            project.status = "completed"
            project.metadata = {
                "requirements": result["requirements"],
                "user_research": result["user_research"],
                "competitor_analysis": result["competitor_analysis"]
            }
        except Exception as e:
            project.status = "failed"
            project.metadata = {"error": str(e)}
            raise
        
        await db.flush()
        await db.refresh(project)
        return project
    
    async def get_project(self, db: AsyncSession, project_id: int) -> PRDProject:
        """Get a project by ID"""
        return await db.get(PRDProject, project_id)
    
    async def list_projects(self, db: AsyncSession, limit: int = 10, offset: int = 0) -> list:
        """List all projects"""
        result = await db.execute(
            select(PRDProject)
            .order_by(PRDProject.created_at.desc())
            .offset(offset)
            .limit(limit)
        )
        return result.scalars().all()
    
    async def update_project(self, db: AsyncSession, project_id: int, **kwargs) -> PRDProject:
        """Update a project"""
        project = await db.get(PRDProject, project_id)
        if not project:
            raise ValueError(f"Project {project_id} not found")
        
        for key, value in kwargs.items():
            if hasattr(project, key):
                setattr(project, key, value)
        
        await db.flush()
        await db.refresh(project)
        return project
    
    async def delete_project(self, db: AsyncSession, project_id: int) -> bool:
        """Delete a project"""
        project = await db.get(PRDProject, project_id)
        if not project:
            return False
        
        await db.delete(project)
        await db.flush()
        return True
