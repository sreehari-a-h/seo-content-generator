from typing import Optional, Tuple
from ..core.config import get_settings


settings = get_settings()


def ensure_project_folder(project_key: str) -> str:
    # Placeholder: In production, create/find folder via Google Drive API
    # Here we return a deterministic fake id for development
    return f"fake-folder-{project_key}"


def upload_markdown_as_docx(project_folder_id: str, title: str, content_markdown: str) -> Tuple[str, Optional[str]]:
    # Placeholder: Convert markdown to DOCX/Google Doc and upload to Drive
    # Return (file_id, web_view_link)
    file_id = f"fake-file-{title.lower().replace(' ', '-')[:20]}"
    web_link = f"https://drive.google.com/file/d/{file_id}/view"
    return file_id, web_link


