# app/schemas/document.py
from pydantic import BaseModel

# Schema for returning document data in API responses
class DocumentResponse(BaseModel):
    id: int
    title: str
    file_path: str
    status: str
    owner_id: int

    class Config:
        orm_mode = True  # Important: allows returning SQLAlchemy objects directly


# Optional: Schema for creating a document (if you want POST body validation)
class DocumentCreate(BaseModel):
    title: str

    class Config:
        orm_mode = True