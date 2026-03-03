from pydantic import BaseModel

# 📄 Document Response Schema
class DocumentResponse(BaseModel):
    id: int
    title: str
    filename: str
    file_path: str
    status: str
    owner_id: str   # UUID → string

    class Config:
        from_attributes = True   # Pydantic v2