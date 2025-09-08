from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..deps import get_db_session
from ..models import Draft, Project
from ..schemas import Draft as DraftSchema
from ..services.gdrive import upload_markdown_as_docx, ensure_project_folder


router = APIRouter()


@router.post("/{draft_id}", response_model=DraftSchema)
def upload_draft(draft_id: int, db: Session = Depends(get_db_session)):
    draft = db.query(Draft).get(draft_id)
    if not draft:
        raise HTTPException(status_code=404, detail="Draft not found")
    project = db.query(Project).get(draft.project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Ensure drive folder
    if not project.drive_folder_id:
        project.drive_folder_id = ensure_project_folder(project.key)
        db.commit()
        db.refresh(project)

    file_id, web_link = upload_markdown_as_docx(project.drive_folder_id, draft.title, draft.content_markdown or "")
    draft.drive_file_id = file_id
    draft.drive_web_view_link = web_link
    draft.status = "uploaded"
    db.commit()
    db.refresh(draft)
    return draft


