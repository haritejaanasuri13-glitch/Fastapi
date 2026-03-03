from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import os
import shutil
from pathlib import Path

from app.core.database import get_db
from app.models.document import Document
from app.schemas.document import DocumentResponse
from app.dependencies.auth import get_current_user, require_role
from app.services.document_service import get_document_by_id

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = "uploads"


# =========================
# 📤 Upload Document (Auth Required)
# =========================
@router.post("/upload", response_model=DocumentResponse)
def upload_document(
    title: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)   # 🔐 Auth required
):
    # Validate file type
    if not file.filename.lower().endswith((".pdf", ".png", ".jpg", ".jpeg")):
        raise HTTPException(400, "Only PDF and images allowed")

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    filename = Path(file.filename).name
    file_path = os.path.join(UPLOAD_DIR, filename)

    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Save DB record
    doc = Document(
        title=title,
        filename=filename,
        file_path=file_path,
        status="pending",
        owner_id=current_user.id
    )

    db.add(doc)
    db.commit()
    db.refresh(doc)

    return doc


# =========================
# 👮 Approve Document (Admin Only)
# =========================
@router.post("/approve/{doc_id}")
def approve_document(
    doc_id: int,
    db: Session = Depends(get_db),
    admin = Depends(require_role("admin"))   # 🔐 RBAC
):
    doc = db.query(Document).filter(
        Document.id == doc_id,
        Document.is_deleted == False
    ).first()

    if not doc:
        raise HTTPException(404, "Document not found")

    doc.status = "approved"
    db.commit()

    return {"message": "Document approved"}


# =========================
# ⬇️ Secure Download
# =========================
@router.get("/{doc_id}/download")
def download_document(
    doc_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    doc = get_document_by_id(db, doc_id)

    if not doc:
        raise HTTPException(404, "Document not found")

    if doc.status != "approved":
        raise HTTPException(403, "Document not approved")

    if doc.is_deleted:
        raise HTTPException(404, "Document deleted")

    return StreamingResponse(
        open(doc.file_path, "rb"),
        media_type="application/octet-stream",
        headers={"Content-Disposition": f"attachment; filename={doc.filename}"}
    )