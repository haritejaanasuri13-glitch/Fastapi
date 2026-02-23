from fastapi import APIRouter, Depends
from app.dependencies.auth import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/")
def list_users(current_user=Depends(get_current_user)):
    return {
        "message": "Authorized",
        "current_user": current_user
    }