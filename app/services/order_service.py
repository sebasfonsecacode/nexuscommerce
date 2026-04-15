from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.repositories.order_repo import OrderRepository
from app.repositories.product_repo import ProductRepository
from app.models.order import Order
from app.models.order_item import OrderItem
from app.schemas.order import OrderCreate, OrderStatusUpdate

class OrderService:
    
    @staticmethod
    def create_new_order(db: Session, user_id: int, order_data: OrderCreate):
        total_amount = 0.0
        db_order_items = []
        
        # 1. Recorremos el carrito de compras que envió el frontend
        for item in order_data.items:
            # 2. Buscamos el producto en la BD para saber su precio y stock REAL
            product = ProductRepository.get_product_by_id(db, item.product_id)
            
            if not product:
                raise HTTPException(status_code=404, detail=f"Producto ID {item.product_id} no encontrado")
                
            if product.stock < item.quantity:
                raise HTTPException(
                    status_code=400, 
                    detail=f"Stock insuficiente para '{product.name}'. Disponible: {product.stock}"
                )
            
            # 3. Matemática: Congelamos el precio y sumamos al total
            frozen_price = product.price
            total_amount += frozen_price * item.quantity
            
            # 4. Descontamos el inventario en la BD
            product.stock -= item.quantity
            
            # 5. Preparamos el recibo detallado (OrderItem)
            db_order_items.append(
                OrderItem(
                    product_id=product.id,
                    quantity=item.quantity,
                    price=frozen_price # ¡El precio se guarda tal cual estaba hoy!
                )
            )
            
        # 6. Preparamos el encabezado de la Orden
        new_order = Order(
            user_id=user_id,
            total=total_amount,
            status="pending"
        )
        
        # 7. La magia de SQLAlchemy: Anexamos los detalles a la orden
        new_order.items = db_order_items
        
        # 8. Finalmente, le decimos al repositorio que guarde todo el paquete
        return OrderRepository.create_order(db, new_order)

    @staticmethod
    def get_my_orders(db: Session, user_id: int, skip: int = 0, limit: int = 100):
        return OrderRepository.get_orders_by_user(db, user_id, skip, limit)
    
    @staticmethod
    def update_order_status(db: Session, order_id: int, status_update: OrderStatusUpdate):
        order = OrderRepository.get_order_by_id(db, order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Orden no encontrada")

        # Regla de negocio: Si ya estaba cancelada, no se puede "des-cancelar"
        if order.status == "cancelled" and status_update.status != "cancelled":
            raise HTTPException(status_code=400, detail="No se puede cancelar una orden cancelada")

        # LA MAGIA: Si la están cancelando AHORA
        if status_update.status == "cancelled" and order.status != "cancelled":
            # Recorremos la factura y devolvemos el stock al inventario
            for item in order.items:
                product = ProductRepository.get_product_by_id(db, item.product_id)
                if product:
                    product.stock += item.quantity # ¡Devolvemos la mercancía!

        # Actualizamos el estado y guardamos
        order.status = status_update.status
        db.commit()
        db.refresh(order)
        return order