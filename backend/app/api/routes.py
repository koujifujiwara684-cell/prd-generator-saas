from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from pydantic import BaseModel
from app.database import get_db
from app.services.prd_service import PRDService
from app.models.prd import PRDProject

router = APIRouter(prefix="/api/prd", tags=["PRD"])
service = PRDService()

class PRDCreateRequest(BaseModel):
    title: str
    description: str

class PRDResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str
    prd_content: str
    progress: int
    created_at: str
    
    class Config:
        from_attributes = True

@router.post("/projects", response_model=PRDResponse)
async def create_project(request: PRDCreateRequest, db: AsyncSession = Depends(get_db)):
    """Create a new PRD project"""
    project = await service.create_project(db, request.title, request.description)
    return project

@router.post("/projects/{project_id}/generate", response_model=PRDResponse)
async def generate_prd(project_id: int, db: AsyncSession = Depends(get_db)):
    """Generate PRD using multi-agent workflow"""
    try:
        project = await service.generate_prd(db, project_id)
        return project
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/projects/{project_id}", response_model=PRDResponse)
async def get_project(project_id: int, db: AsyncSession = Depends(get_db)):
    """Get a project by ID"""
    project = await service.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@router.get("/projects", response_model=List[PRDResponse])
async def list_projects(limit: int = 10, offset: int = 0, db: AsyncSession = Depends(get_db)):
    """List all projects"""
    return await service.list_projects(db, limit, offset)

@router.put("/projects/{project_id}", response_model=PRDResponse)
async def update_project(project_id: int, request: PRDCreateRequest, db: AsyncSession = Depends(get_db)):
    """Update a project"""
    try:
        project = await service.update_project(db, project_id, title=request.title, description=request.description)
        return project
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/projects/{project_id}")
async def delete_project(project_id: int, db: AsyncSession = Depends(get_db)):
    """Delete a project"""
    success = await service.delete_project(db, project_id)
    if not success:
        raise HTTPException(status_code=404, detail="Project not found")
    return {"message": "Project deleted"}
