from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import SQLAlchemyError

from app.api import auth, health
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine

app = FastAPI(title=settings.project_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.api_cors_origins.split(",") if o.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup() -> None:
    try:
        Base.metadata.create_all(bind=engine)
    except SQLAlchemyError:
        # Keep app bootable in environments where DB may be provisioned later.
        pass


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "api", "status": "ok"}


app.include_router(health.router)
app.include_router(auth.router)
