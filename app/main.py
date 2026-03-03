from fastapi import FastAPI
from app.core.database import Base, engine

# ⭐ Import models BEFORE create_all
from app.models import user, document

# ⭐ Import routers
from app.routes import auth, users, documents

# ⭐ Rate limiting
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.middleware import SlowAPIMiddleware

app = FastAPI(title="Document Management API")


# =========================
# 🔥 Rate Limiter Setup
# =========================
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)


# =========================
# 🗄 Create tables on startup
# =========================
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


# =========================
# 📌 Include Routers
# =========================
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(documents.router)


# =========================
# ❤️ Health / Home
# =========================
@app.get("/")
def home():
    return {"message": "Document Management API Running"}