from collections import defaultdict
from decimal import Decimal
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.customers.models import Customer
from app.domains.leads.models import Lead
from app.domains.pipeline.models import PipelineEntry, PipelineEvent, PipelineStage
from app.domains.pipeline.schemas import PipelineBoardLead, PipelineBoardStage, PipelineMoveRequest


def list_stages(db: Session) -> list[PipelineStage]:
    return db.execute(select(PipelineStage).order_by(PipelineStage.position.asc())).scalars().all()


def get_board(db: Session) -> list[PipelineBoardStage]:
    stages = list_stages(db)
    if not stages:
        return []

    stage_ids = [s.id for s in stages]

    rows = db.execute(
        select(PipelineEntry, Lead, Customer)
        .join(Lead, Lead.id == PipelineEntry.lead_id)
        .join(Customer, Customer.id == Lead.customer_id, isouter=True)
        .where(PipelineEntry.stage_id.in_(stage_ids))
        .order_by(Lead.updated_at.desc())
    ).all()

    grouped: dict[UUID, list[PipelineBoardLead]] = defaultdict(list)

    for entry, lead, customer in rows:
        estimated_value = float(lead.estimated_value) if isinstance(lead.estimated_value, Decimal) else lead.estimated_value
        grouped[entry.stage_id].append(
            PipelineBoardLead(
                id=lead.id,
                customer_id=lead.customer_id,
                customer_name=customer.name if customer else None,
                title=lead.title,
                status=lead.status,
                source=lead.source,
                estimated_value=estimated_value,
                updated_at=lead.updated_at,
            )
        )

    board: list[PipelineBoardStage] = []
    for stage in stages:
        board.append(
            PipelineBoardStage(
                id=stage.id,
                name=stage.name,
                position=stage.position,
                color=stage.color,
                is_terminal=stage.is_terminal,
                leads=grouped.get(stage.id, []),
            )
        )
    return board


def move_lead(db: Session, payload: PipelineMoveRequest) -> PipelineEntry:
    lead = db.get(Lead, payload.lead_id)
    if not lead:
        raise ValueError("Lead not found")

    to_stage = db.get(PipelineStage, payload.to_stage_id)
    if not to_stage:
        raise ValueError("Target stage not found")

    entry = db.execute(select(PipelineEntry).where(PipelineEntry.lead_id == payload.lead_id)).scalar_one_or_none()
    from_stage_id = entry.stage_id if entry else None

    if entry:
        entry.stage_id = payload.to_stage_id
        entry.notes = payload.notes
    else:
        entry = PipelineEntry(lead_id=payload.lead_id, stage_id=payload.to_stage_id, notes=payload.notes)
        db.add(entry)

    event = PipelineEvent(
        lead_id=payload.lead_id,
        from_stage_id=from_stage_id,
        to_stage_id=payload.to_stage_id,
        changed_by=None,
        notes=payload.notes,
    )
    db.add(event)
    db.commit()
    db.refresh(entry)
    return entry
