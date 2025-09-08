from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..deps import get_db_session
from ..models import Topic, Project
from ..schemas import Topic as TopicSchema, TopicCreate, GenerateTopicsRequest
from ..services.ubersuggest import fetch_topics


router = APIRouter()


@router.get("/{project_id}", response_model=list[TopicSchema])
def list_topics(project_id: int, db: Session = Depends(get_db_session)):
    return db.query(Topic).filter(Topic.project_id == project_id).order_by(Topic.created_at.desc()).all()


@router.post("/generate", response_model=list[TopicSchema])
async def generate_topics(payload: GenerateTopicsRequest, db: Session = Depends(get_db_session)):
    project = db.query(Project).get(payload.project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    suggestions = await fetch_topics(payload.seed_keyword, payload.max_results)
    created: list[Topic] = []
    for s in suggestions:
        title = s.get("title") or payload.seed_keyword
        topic = Topic(project_id=payload.project_id, seed_keyword=payload.seed_keyword, title=title, source_data=s, status="suggested")
        db.add(topic)
        created.append(topic)
    db.commit()
    for t in created:
        db.refresh(t)
    return created


