from datetime import datetime

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.user import UserCreate
from app.repositories.auth_repo import AuthRepository
from app.security import get_password_hash, verify_password

class AuthService:
    
    @staticmethod
    def register_new_user(db: Session, user: UserCreate):
        current_year = datetime.now().year
        age = current_year - user.birth_year
        
        if age < 18:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Debes ser mayor de edad para registrarte en NexusCommerce"
            )
        existing_user = AuthRepository.get_user_by_email(db, user.email)
        
        if existing_user:
            raise HTTPException(status_code=400, detail="El email ya está registrado")
        
        hashed_password = get_password_hash(user.password)
        
        new_user = AuthRepository.create_user(db, user, hashed_password)
        return new_user

    @staticmethod
    def authenticate_user(db: Session, form_data: OAuth2PasswordRequestForm):
        user = AuthRepository.get_user_by_email(db, form_data.username)
        
        if not user or not verify_password(form_data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email o contraseña incorrectos",
                headers={"WWW-Authenticate": "Bearer"},
            )