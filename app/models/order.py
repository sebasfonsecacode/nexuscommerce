from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False) # ¿Quién compra?
    total = Column(Float, nullable=False, default=0.0) # Suma de todo
    status = Column(String, default="pending") # pending, paid, shipped, cancelled
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relaciones
    user = relationship("User", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")