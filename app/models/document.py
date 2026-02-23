# app/models/document.py
from sqlalchemy import Column, Integer, String
from app.core.database import Base  # import Base from database.py

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    status = Column(String, default="pending")
    uploaded_by = Column(String, nullable=False)