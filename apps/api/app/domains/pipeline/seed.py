from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.customers.models import Customer  # noqa: F401
from app.domains.leads.models import Lead  # noqa: F401
from app.domains.pipeline.models import PipelineStage

DEFAULT_STAGES = [
    ("New Lead", 1, "#22c55e", False),
    ("Contacted", 2, "#3b82f6", False),
    ("Estimate Sent", 3, "#8b5cf6", False),
    ("Estimate Accepted", 4, "#14b8a6", False),
    ("Job Scheduled", 5, "#f59e0b", False),
    ("Job Complete", 6, "#10b981", True),
    ("Lost", 7, "#ef4444", True),
]


def seed_pipeline_stages(db: Session) -> None:
    existing = set(db.execute(select(PipelineStage.name)).scalars().all())

    for name, position, color, is_terminal in DEFAULT_STAGES:
        if name in existing:
            continue
        db.add(PipelineStage(name=name, position=position, color=color, is_terminal=is_terminal))

    db.commit()
