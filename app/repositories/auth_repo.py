from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate

class AuthRepository:
    
    @staticmethod
    def get_user_by_email(db: Session, email: str):
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def create_user(db: Session, user_data: UserCreate, hashed_password: str):
        db_user = User(
            email=user_data.email,
            hashed_password=hashed_password,
            full_name=user_data.full_name,
            phone=user_data.phone,
            birth_year=user_data.birth_year,
            is_b2b=user_data.is_b2b
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user