from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class PipelineStageRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    position: int
    color: str
    is_terminal: bool
    created_at: datetime


class PipelineBoardLead(BaseModel):
    id: UUID
    customer_id: UUID
    customer_name: str | None = None
    title: str
    status: str
    source: str | None = None
    estimated_value: float | None = None
    updated_at: datetime


class PipelineBoardStage(BaseModel):
    id: UUID
    name: str
    position: int
    color: str
    is_terminal: bool
    leads: list[PipelineBoardLead]


class PipelineMoveRequest(BaseModel):
    lead_id: UUID
    to_stage_id: UUID
    notes: str | None = None
