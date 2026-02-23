# app/routes/documents.py
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db 
from app.models.document import Document
from app.schemas.document import DocumentResponse
import shutil
import os
from pathlib import Path

router = APIRouter(prefix="/documents", tags=["Documents"])
UPLOAD_DIR = "uploads"

# Dummy current user for now (replace with JWT auth later)
def get_current_user():
    class User:
        id = 1
    return User()

@router.post("/upload", response_model=DocumentResponse)
def upload_document(title: str, file: UploadFile = File(...), db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    
    # Validate file type
    if not file.filename.lower().endswith((".pdf", ".png", ".jpg", ".jpeg")):
        raise HTTPException(status_code=400, detail="Invalid file type. Only PDF/images allowed.")

    # Ensure folder exists
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # Safe file path
    filename = Path(file.filename).name
    file_path = os.path.join(UPLOAD_DIR, filename)

    # Save file locally
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # Save metadata in DB
    db_document = Document(
        title=title,
        file_path=file_path,
        status="pending",
        owner_id=current_user.id
    )
    db.add(db_document)
    db.commit()
    db.refresh(db_document)

    return db_document