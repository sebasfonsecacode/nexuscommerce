from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.payment_service import PaymentService
from app.dependencies import get_current_user
from app.config import settings # <-- Importamos nuestro gestor de configuraciones

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/checkout/{order_id}")
def create_checkout(
    order_id: int, 
    db: Session = Depends(get_db), 
    current_user = Depends(get_current_user)
):
    if not settings.STRIPE_SECRET_KEY:
        raise HTTPException(status_code=500, detail="Falta configurar STRIPE_SECRET_KEY en el servidor")
        
    return PaymentService.create_checkout_session(db, order_id, settings.STRIPE_SECRET_KEY)