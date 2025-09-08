from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..schemas import GoogleAuthRequest, GoogleAuthResponse, User as UserSchema
from ..models import User
from ..db import get_db
from ..core.config import get_settings
import jwt


router = APIRouter()
settings = get_settings()


@router.post("/google", response_model=GoogleAuthResponse)
def google_login(payload: GoogleAuthRequest, db: Session = Depends(get_db)):
    # Debug auth: accept email without verification
    email = payload.email or "debug@example.com"
    user = db.query(User).filter(User.email == email).first()
    if not user:
        user = User(email=email, name=email.split("@")[0].title())
        db.add(user)
        db.commit()
        db.refresh(user)

    token = jwt.encode({"sub": str(user.id)}, settings.app_name, algorithm="HS256")
    return GoogleAuthResponse(user=UserSchema.model_validate(user), token=token)


