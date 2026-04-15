import stripe
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.repositories.order_repo import OrderRepository

class PaymentService:
    @staticmethod
    def create_checkout_session(db: Session, order_id: int, stripe_secret_key: str):
        # Configuramos la llave secreta
        stripe.api_key = stripe_secret_key
        
        # 1. Buscamos la orden
        order = OrderRepository.get_order_by_id(db, order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Orden no encontrada")
            
        if order.status != "pending":
            raise HTTPException(status_code=400, detail="Solo se pueden pagar órdenes en estado 'pending'")

        # 2. Traducimos nuestro carrito al idioma que entiende Stripe
        line_items = []
        for item in order.items:
            line_items.append({
                "price_data": {
                    "currency": "usd", # Usaremos USD para el entorno de pruebas
                    "product_data": {
                        "name": item.product.name, # Gracias a SQLAlchemy, esto trae el nombre automáticamente
                    },
                    "unit_amount": int(item.price * 100), # Multiplicamos por 100 (Regla de los centavos)
                },
                "quantity": item.quantity,
            })

        # 3. Solicitamos la creación del "Ticket" (Checkout Session) a los servidores de Stripe
        try:
            checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=line_items,
                mode='payment',
                # A donde irá el usuario si el pago es exitoso
                success_url='http://localhost:3000/success?session_id={CHECKOUT_SESSION_ID}',
                # A donde irá el usuario si se arrepiente y le da a la flecha de volver
                cancel_url='http://localhost:3000/cancel',
                # EL TRUCO MAESTRO: Guardamos el ID de nuestra orden de forma invisible
                metadata={"order_id": order.id} 
            )
            
            # Devolvemos la URL mágica
            return {"checkout_url": checkout_session.url}
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))