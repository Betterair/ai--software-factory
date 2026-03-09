from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.leads.models import Lead
from app.domains.leads.schemas import LeadCreate, LeadUpdate


def list_leads(db: Session) -> list[Lead]:
    return db.execute(select(Lead).order_by(Lead.created_at.desc())).scalars().all()


def get_lead(db: Session, lead_id: UUID) -> Lead | None:
    return db.get(Lead, lead_id)


def create_lead(db: Session, payload: LeadCreate) -> Lead:
    lead = Lead(**payload.model_dump())
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead


def update_lead(db: Session, lead: Lead, payload: LeadUpdate) -> Lead:
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(lead, field, value)
    db.commit()
    db.refresh(lead)
    return lead
