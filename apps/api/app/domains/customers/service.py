from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.customers.models import Customer
from app.domains.customers.schemas import CustomerCreate, CustomerUpdate


def list_customers(db: Session) -> list[Customer]:
    return db.execute(select(Customer).order_by(Customer.created_at.desc())).scalars().all()


def get_customer(db: Session, customer_id: UUID) -> Customer | None:
    return db.get(Customer, customer_id)


def create_customer(db: Session, payload: CustomerCreate) -> Customer:
    customer = Customer(**payload.model_dump())
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


def update_customer(db: Session, customer: Customer, payload: CustomerUpdate) -> Customer:
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(customer, field, value)
    db.commit()
    db.refresh(customer)
    return customer
