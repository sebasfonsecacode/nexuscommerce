from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.order import OrderCreate, OrderOut, OrderStatusUpdate
from app.services.order_service import OrderService
from app.dependencies import get_current_user, get_current_admin_user

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("/", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
def create_order(
    order_data: OrderCreate, 
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return OrderService.create_new_order(db, current_user.id, order_data)

@router.get("/me", response_model=List[OrderOut])
def get_my_orders(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return OrderService.get_my_orders(db, current_user.id, skip, limit)

@router.patch("/{order_id}/status", response_model=OrderOut)
def update_order_status(
    order_id: int,
    status_update: OrderStatusUpdate,
    db: Session = Depends(get_db),
    admin_user = Depends(get_current_admin_user)
):
    return OrderService.update_order_status(db, order_id, status_update)