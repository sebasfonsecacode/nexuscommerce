from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.repositories.category_repo import CategoryRepository
from app.schemas.category import CategoryCreate

class CategoryService:
    @staticmethod
    def get_categories(db: Session, skip: int = 0, limit: int = 100):
        return CategoryRepository.get_categories(db, skip, limit)

    @staticmethod
    def create_category(db: Session, category: CategoryCreate):
        # Validamos que no intenten crear "Electrónica" dos veces
        existing = CategoryRepository.get_category_by_name(db, category.name)
        if existing:
            raise HTTPException(status_code=400, detail="Esta categoría ya existe")
        return CategoryRepository.create_category(db, category)