from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    full_name = Column(String, nullable=True)
    phone = Column(String, nullable=True)

    birth_year = Column(Integer, nullable=True)

    role = Column(String, server_default="user", nullable=False)
    
    # Si es False = B2C (Cliente normal) | Si es True = B2B (Mayorista)
    is_b2b = Column(Boolean, default=False) 
    is_active = Column(Boolean, default=True)

    orders = relationship("Order", back_populates="user")