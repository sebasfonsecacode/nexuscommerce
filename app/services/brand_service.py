from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.repositories.brand_repo import BrandRepository
from app.schemas.brand import BrandCreate

class BrandService:
    @staticmethod
    def get_brands(db: Session, skip: int = 0, limit: int = 100):
        return BrandRepository.get_brands(db, skip, limit)

    @staticmethod
    def create_brand(db: Session, brand: BrandCreate):
        existing = BrandRepository.get_brand_by_name(db, brand.name)
        if existing:
            raise HTTPException(status_code=400, detail="Esta marca ya existe")
        return BrandRepository.create_brand(db, brand)