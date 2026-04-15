from sqlalchemy.orm import Session
from app.models.brand import Brand
from app.schemas.brand import BrandCreate

class BrandRepository:
    @staticmethod
    def get_brands(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Brand).offset(skip).limit(limit).all()

    @staticmethod
    def get_brand_by_name(db: Session, name: str):
        return db.query(Brand).filter(Brand.name == name).first()

    @staticmethod
    def create_brand(db: Session, brand: BrandCreate):
        db_brand = Brand(name=brand.name)
        db.add(db_brand)
        db.commit()
        db.refresh(db_brand)
        return db_brand