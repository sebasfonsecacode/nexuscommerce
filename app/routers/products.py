from fastapi import APIRouter, Depends, status, File, UploadFile, Form
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.schemas.product import ProductCreate, ProductOut, ProductUpdate
from app.services.product_service import ProductService
from app.dependencies import get_current_admin_user # <-- Traemos a nuestro Guardián

router = APIRouter(prefix="/products", tags=["Products"])

# 🟢 RUTA PÚBLICA: Cualquier persona en internet puede ver el catálogo
@router.get("/", response_model=List[ProductOut])
def list_products(
    search: Optional[str] = None,
    category_id: Optional[int] = None, # <-- Parámetro de URL
    brand_id: Optional[int] = None,    # <-- Parámetro de URL
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db)
):
    return ProductService.get_all_products(db, skip=skip, limit=limit, search=search)

# 🔴 RUTA PROTEGIDA (ADMIN): Crear un producto nuevo
@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(
    name: str = Form(...),
    sku: str = Form(...),
    price: float = Form(...),
    stock: int = Form(0),
    description: Optional[str] = Form(None),
    category_id: Optional[int] = Form(None),
    brand_id: Optional[int] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    admin_user = Depends(get_current_admin_user)
):
    product_data = ProductCreate(
        name=name, sku=sku, price=price, stock=stock, 
        description=description, category_id=category_id, brand_id=brand_id
    )
    return ProductService.create_new_product(db, product_data, image)

@router.put("/{product_id}", response_model=ProductOut)
def update_product(
    product_id: int, 
    name: Optional[str] = Form(None),
    sku: Optional[str] = Form(None),
    price: Optional[float] = Form(None),
    stock: Optional[int] = Form(None),
    description: Optional[str] = Form(None),
    category_id: Optional[int] = Form(None),
    brand_id: Optional[int] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    admin_user = Depends(get_current_admin_user)
):
    product_data = ProductUpdate(
        name=name, sku=sku, price=price, stock=stock, 
        description=description, category_id=category_id, brand_id=brand_id
    )
    return ProductService.update_product(db, product_id, product_data, image)

@router.delete("/{product_id}")
def delete_product(
    product_id: int, 
    db: Session = Depends(get_db),
    admin_user = Depends(get_current_admin_user)
):
    return ProductService.delete_product(db, product_id)