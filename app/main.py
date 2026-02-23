from fastapi import FastAPI
from app.core.database import Base, engine
from app.routes import auth, users, documents

app = FastAPI(title="Document Management API")


# ✅ Create tables only when app starts
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(documents.router)


@app.get("/")
def home():
    return {"message": "Document Management API Running"}