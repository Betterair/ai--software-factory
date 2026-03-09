from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth, health
from app.core.config import settings
from app.domains.customers.routes import router as customers_router
from app.domains.leads.routes import router as leads_router
from app.domains.pipeline.routes import router as pipeline_router

app = FastAPI(title=settings.project_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.allowed_origins.split(",") if o.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "api", "status": "ok"}


app.include_router(health.router)
app.include_router(auth.router)
app.include_router(customers_router)
app.include_router(leads_router)
app.include_router(pipeline_router)
