from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import get_settings
from .db import Base, engine
from .routers import auth, projects, topics, drafts, upload
from .initial_data import ensure_seed_data


settings = get_settings()

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    ensure_seed_data()


@app.get("/")
def read_root():
    return {"name": settings.app_name, "environment": settings.environment}


app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(topics.router, prefix="/topics", tags=["topics"])
app.include_router(drafts.router, prefix="/drafts", tags=["drafts"])
app.include_router(upload.router, prefix="/upload", tags=["upload"])


