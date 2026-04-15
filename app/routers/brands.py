from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas.brand import BrandCreate, BrandOut
from app.services.brand_service import BrandService
from app.dependencies import get_current_admin_user

router = APIRouter(prefix="/brands", tags=["Brands"])

@router.get("/", response_model=List[BrandOut])
def list_brands(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return BrandService.get_brands(db, skip=skip, limit=limit)

@router.post("/", response_model=BrandOut, status_code=status.HTTP_201_CREATED)
def create_brand(brand: BrandCreate, db: Session = Depends(get_db), admin_user = Depends(get_current_admin_user)):
    return BrandService.create_brand(db, brand)