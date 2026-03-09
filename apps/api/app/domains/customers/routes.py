from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.customers.schemas import CustomerCreate, CustomerRead, CustomerUpdate
from app.domains.customers.service import create_customer, get_customer, list_customers, update_customer

router = APIRouter(prefix="/api/customers", tags=["customers"])


@router.get("", response_model=list[CustomerRead])
def customers(db: Session = Depends(get_db)) -> list[CustomerRead]:
    # TODO: attach auth dependency for role-based access
    return list_customers(db)


@router.get("/{customer_id}", response_model=CustomerRead)
def customer_by_id(customer_id: UUID, db: Session = Depends(get_db)) -> CustomerRead:
    # TODO: attach auth dependency for role-based access
    customer = get_customer(db, customer_id)
    if not customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    return customer


@router.post("", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
def create_customer_handler(payload: CustomerCreate, db: Session = Depends(get_db)) -> CustomerRead:
    # TODO: attach auth dependency for role-based access
    return create_customer(db, payload)


@router.patch("/{customer_id}", response_model=CustomerRead)
def update_customer_handler(customer_id: UUID, payload: CustomerUpdate, db: Session = Depends(get_db)) -> CustomerRead:
    # TODO: attach auth dependency for role-based access
    customer = get_customer(db, customer_id)
    if not customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    return update_customer(db, customer, payload)
