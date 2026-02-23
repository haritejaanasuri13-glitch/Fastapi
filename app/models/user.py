# models/user.py
from sqlalchemy import Column, String, Boolean
from app.core.database import Base
import uuid

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(String, default="user")  # user/admin
    is_active = Column(Boolean, default=True)
