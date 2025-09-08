from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from .db import get_db
from .models import User
from .core.config import get_settings
import jwt
from jwt import PyJWTError


settings = get_settings()


def get_db_session(db: Session = Depends(get_db)):
    return db


def get_current_user(token: str | None = None, db: Session = Depends(get_db)) -> User | None:
    # Simple debug auth: if debug_auth, allow missing token for now
    if settings.debug_auth and not token:
        user = db.query(User).filter(User.email == "debug@example.com").first()
        if not user:
            user = User(email="debug@example.com", name="Debug User")
            db.add(user)
            db.commit()
            db.refresh(user)
        return user

    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")

    try:
        payload = jwt.decode(token, settings.app_name, algorithms=["HS256"])  # using app_name as simple secret
        user_id: int = int(payload.get("sub"))
    except (PyJWTError, ValueError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user


