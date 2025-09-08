from sqlalchemy.orm import Session
from .db import SessionLocal
from .models import Project


def ensure_seed_data():
    db: Session = SessionLocal()
    try:
        key = "offplan-market"
        project = db.query(Project).filter(Project.key == key).first()
        if not project:
            project = Project(name="Offplan Market", key=key)
            db.add(project)
            db.commit()
    finally:
        db.close()


