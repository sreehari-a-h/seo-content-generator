from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel


# Users
class UserBase(BaseModel):
    email: str
    name: Optional[str] = None


class UserCreate(UserBase):
    google_sub: Optional[str] = None


class User(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Projects
class ProjectBase(BaseModel):
    name: str
    key: str


class ProjectCreate(ProjectBase):
    pass


class Project(ProjectBase):
    id: int
    drive_folder_id: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Topics
class TopicBase(BaseModel):
    project_id: int
    seed_keyword: str
    title: str


class TopicCreate(TopicBase):
    source_data: Optional[dict] = None


class Topic(TopicBase):
    id: int
    status: str
    created_at: datetime
    source_data: Optional[dict] = None

    class Config:
        from_attributes = True


# Drafts
class DraftBase(BaseModel):
    project_id: int
    topic_id: Optional[int] = None
    title: str
    tone: Optional[str] = None
    audience: Optional[str] = None
    word_count: Optional[int] = None


class DraftCreate(DraftBase):
    content_markdown: Optional[str] = None


class Draft(DraftBase):
    id: int
    status: str
    content_markdown: Optional[str] = None
    drive_file_id: Optional[str] = None
    drive_web_view_link: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# Auth
class GoogleAuthRequest(BaseModel):
    id_token: Optional[str] = None
    email: Optional[str] = None


class GoogleAuthResponse(BaseModel):
    user: User
    token: str


# Requests
class GenerateTopicsRequest(BaseModel):
    project_id: int
    seed_keyword: str
    max_results: int = 10


class GenerateDraftRequest(BaseModel):
    topic_id: int
    tone: Optional[str] = None
    audience: Optional[str] = None
    word_count: Optional[int] = 1200


