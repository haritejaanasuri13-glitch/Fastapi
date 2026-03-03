from sqlalchemy import Column, Integer, String
from app.core.database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)        # ✅ ADD THIS
    filename = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    status = Column(String, default="pending")
    owner_id = Column(Integer, nullable=False)    # ✅ ADD THIS