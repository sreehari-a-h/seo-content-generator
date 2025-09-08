from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..deps import get_db_session
from ..models import Draft, Topic, Project
from ..schemas import Draft as DraftSchema, DraftCreate, GenerateDraftRequest
from ..services.openai_gen import generate_article_markdown
from ..core.config import get_settings
from datetime import datetime, timedelta


router = APIRouter()
settings = get_settings()


@router.get("/{project_id}", response_model=list[DraftSchema])
def list_drafts(project_id: int, db: Session = Depends(get_db_session)):
    return db.query(Draft).filter(Draft.project_id == project_id).order_by(Draft.created_at.desc()).all()


@router.get("/item/{draft_id}", response_model=DraftSchema)
def get_draft(draft_id: int, db: Session = Depends(get_db_session)):
    draft = db.query(Draft).get(draft_id)
    if not draft:
        raise HTTPException(status_code=404, detail="Draft not found")
    return draft


@router.post("/generate", response_model=DraftSchema)
def generate_draft(payload: GenerateDraftRequest, db: Session = Depends(get_db_session)):
    topic = db.query(Topic).get(payload.topic_id)
    if not topic:
        raise HTTPException(status_code=404, detail="Topic not found")
    project = db.query(Project).get(topic.project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Cost control: limit drafts per day per project
    since = datetime.utcnow() - timedelta(days=1)
    count_24h = db.query(Draft).filter(Draft.project_id == project.id, Draft.created_at >= since).count()
    if count_24h >= settings.max_drafts_per_day:
        raise HTTPException(status_code=429, detail=f"Daily draft limit reached: {settings.max_drafts_per_day}")

    content = generate_article_markdown(topic.title, payload.word_count, payload.tone, payload.audience)
    draft = Draft(
        project_id=project.id,
        topic_id=topic.id,
        title=topic.title,
        content_markdown=content,
        tone=payload.tone,
        audience=payload.audience,
        word_count=payload.word_count,
        status="drafted",
    )
    db.add(draft)
    db.commit()
    db.refresh(draft)
    return draft


