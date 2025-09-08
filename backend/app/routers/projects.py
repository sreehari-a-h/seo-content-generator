from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..deps import get_db_session
from ..models import Project
from ..schemas import Project as ProjectSchema, ProjectCreate
from ..services.gdrive import ensure_project_folder


router = APIRouter()


@router.get("/", response_model=list[ProjectSchema])
def list_projects(db: Session = Depends(get_db_session)):
    return db.query(Project).order_by(Project.name.asc()).all()


@router.post("/", response_model=ProjectSchema)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db_session)):
    existing = db.query(Project).filter(Project.key == payload.key).first()
    if existing:
        raise HTTPException(status_code=400, detail="Project key already exists")
    project = Project(name=payload.name, key=payload.key)
    db.add(project)
    db.commit()
    db.refresh(project)

    # Ensure Drive folder
    folder_id = ensure_project_folder(project.key)
    project.drive_folder_id = folder_id
    db.commit()
    db.refresh(project)
    return project


