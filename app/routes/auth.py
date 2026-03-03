from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from slowapi.util import get_remote_address
from slowapi import Limiter

from app.core.database import get_db
from app.core.security import verify_password, create_access_token, hash_password
from app.models.user import User
from fastapi import Request

router = APIRouter(prefix="/auth", tags=["Auth"])

# 🔥 Rate limiter
limiter = Limiter(key_func=get_remote_address)


# ================= REGISTER =================
@router.post("/register")
def register(email: str, password: str, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        return {"error": "Email already registered"}

    new_user = User(
        email=email,
        password=hash_password(password),
        role="user"
    )

    db.add(new_user)
    db.commit()

    return {"message": "User registered successfully"}


# ================= LOGIN (Rate Limited) =================
@router.post("/login")
@limiter.limit("5/minute")   # 🔥 Brute-force protection
def login(
    request: Request,   # ⭐ REQUIRED for SlowAPI
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == form_data.username).first()

    if not user or not verify_password(form_data.password, user.password):
        return {"error": "Invalid credentials"}

    token = create_access_token({
        "sub": user.email,
        "role": user.role
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }