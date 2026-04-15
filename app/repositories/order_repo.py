from sqlalchemy.orm import Session
from app.models.order import Order

class OrderRepository:
    
    @staticmethod
    def get_all_orders(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Order).offset(skip).limit(limit).all()

    @staticmethod
    def get_orders_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100):
        return db.query(Order).filter(Order.user_id == user_id).offset(skip).limit(limit).all()

    @staticmethod
    def get_order_by_id(db: Session, order_id: int):
        return db.query(Order).filter(Order.id == order_id).first()
    
    @staticmethod
    def create_order(db: Session, db_order: Order):
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return db_order