from sqlalchemy.orm import Session
from datetime import datetime

from app.models.document import Document



# =========================
# 📤 Upload Document
# =========================
def create_document(
    db: Session,
    title: str,
    filename: str,
    file_path: str,
    owner_id: int
):
    db_document = Document(
        title=title,
        filename=filename,
        file_path=file_path,
        status="pending",
        owner_id=owner_id,
        is_deleted=False
    )

    db.add(db_document)
    db.commit()
    db.refresh(db_document)

    # 🔥 Audit trail entry
    history = DocumentStatusHistory(
        document_id=db_document.id,
        status="pending",
        changed_by=owner_id,
        reason="Document uploaded"
    )

    db.add(history)
    db.commit()

    return db_document


# =========================
# 👮 Approve Document
# =========================
def approve_document(db: Session, doc_id: int, changed_by: int):

    doc = db.query(Document).filter(
        Document.id == doc_id,
        Document.is_deleted == False
    ).first()

    if not doc:
        return None

    doc.status = "approved"

    history = DocumentStatusHistory(
        document_id=doc_id,
        status="approved",
        changed_by=changed_by,
        reason="Approved by admin"
    )

    db.add(history)
    db.commit()

    return doc


# =========================
# ❌ Reject Document
# =========================
def reject_document(db: Session, doc_id: int, changed_by: int, reason: str):

    doc = db.query(Document).filter(
        Document.id == doc_id,
        Document.is_deleted == False
    ).first()

    if not doc:
        return None

    doc.status = "rejected"

    history = DocumentStatusHistory(
        document_id=doc_id,
        status="rejected",
        changed_by=changed_by,
        reason=reason
    )

    db.add(history)
    db.commit()

    return doc


# =========================
# 🗑 Soft Delete Document
# =========================
def soft_delete_document(db: Session, doc_id: int, changed_by: int):

    doc = db.query(Document).filter(
        Document.id == doc_id,
        Document.is_deleted == False
    ).first()

    if not doc:
        return None

    doc.is_deleted = True
    doc.deleted_at = datetime.utcnow()

    history = DocumentStatusHistory(
        document_id=doc_id,
        status="deleted",
        changed_by=changed_by,
        reason="Soft deleted"
    )

    db.add(history)
    db.commit()

    return doc


# =========================
# 🔍 Get Document by ID
# =========================
def get_document_by_id(db: Session, doc_id: int):

    return db.query(Document).filter(
        Document.id == doc_id,
        Document.is_deleted == False
    ).first()


# =========================
# 📄 Get All Active Documents
# =========================
def get_all_documents(db: Session):

    return db.query(Document).filter(
        Document.is_deleted == False
    ).all()


# =========================
# 📊 Get Document History
# =========================
def get_document_history(db: Session, doc_id: int):

    return db.query(DocumentStatusHistory).filter(
        DocumentStatusHistory.document_id == doc_id
    ).all()