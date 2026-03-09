from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.leads.schemas import LeadCreate, LeadRead, LeadUpdate
from app.domains.leads.service import create_lead, get_lead, list_leads, update_lead

router = APIRouter(prefix="/api/leads", tags=["leads"])


@router.get("", response_model=list[LeadRead])
def leads(db: Session = Depends(get_db)) -> list[LeadRead]:
    # TODO: attach auth dependency for role-based access
    return list_leads(db)


@router.get("/{lead_id}", response_model=LeadRead)
def lead_by_id(lead_id: UUID, db: Session = Depends(get_db)) -> LeadRead:
    # TODO: attach auth dependency for role-based access
    lead = get_lead(db, lead_id)
    if not lead:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")
    return lead


@router.post("", response_model=LeadRead, status_code=status.HTTP_201_CREATED)
def create_lead_handler(payload: LeadCreate, db: Session = Depends(get_db)) -> LeadRead:
    # TODO: attach auth dependency for role-based access
    return create_lead(db, payload)


@router.patch("/{lead_id}", response_model=LeadRead)
def update_lead_handler(lead_id: UUID, payload: LeadUpdate, db: Session = Depends(get_db)) -> LeadRead:
    # TODO: attach auth dependency for role-based access
    lead = get_lead(db, lead_id)
    if not lead:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")
    return update_lead(db, lead, payload)
