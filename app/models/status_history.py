from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.core.database import Base


class DocumentStatusHistory(Base):
    __tablename__ = "document_status_history"

    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("documents.id"))
    status = Column(String)
    changed_by = Column(Integer, ForeignKey("users.id"))
    reason = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)