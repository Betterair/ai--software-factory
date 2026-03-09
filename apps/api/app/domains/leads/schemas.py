from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class LeadBase(BaseModel):
    customer_id: UUID
    title: str
    description: str | None = None
    status: str = "new"
    source: str | None = None
    assigned_to: int | None = None
    estimated_value: Decimal | None = None


class LeadCreate(LeadBase):
    pass


class LeadUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    source: str | None = None
    assigned_to: int | None = None
    estimated_value: Decimal | None = None


class LeadRead(LeadBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    created_at: datetime
    updated_at: datetime
