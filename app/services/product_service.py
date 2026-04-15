import shutil
import os
import uuid
from sqlalchemy.orm import Session
from fastapi import HTTPException, status, UploadFile

from app.repositories.product_repo import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate

class ProductService:

    @staticmethod
    def _save_file(file: UploadFile) -> str:
        os.makedirs("static/images", exist_ok=True)
        unique_filename = f"{uuid.uuid4().hex[:8]}_{file.filename}"
        file_location = f"static/images/{unique_filename}"
        
        with open(file_location, "wb+") as file_object:
            shutil.copyfileobj(file.file, file_object)
        
        return f"/{file_location}"
    
    @staticmethod
    def create_new_product(db: Session, product: ProductCreate, file: UploadFile = None):
        existing_product = ProductRepository.get_product_by_sku(db, product.sku)
        if existing_product:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe un producto con el código SKU: '{product.sku}'"
            )
        
        if file and file.content_type.startswith("image/"):
            product.image_url = ProductService._save_file(file)
        
        return ProductRepository.create_product(db, product)

    @staticmethod
    def get_all_products(db: Session, skip: int = 0, limit: int = 100, search: str = None):
        return ProductRepository.get_products(db, skip=skip, limit=limit, search=search)
    
    @staticmethod
    def update_product(db: Session, product_id: int, product_data: ProductUpdate, file: UploadFile = None):
        if product_data.sku:
            existing = ProductRepository.get_product_by_sku(db, product_data.sku)
            if existing and existing.id != product_id:
                raise HTTPException(status_code=400, detail="El SKU ya está en uso por otro producto")
            
        if file and file.content_type.startswith("image/"):
            product_data.image_url = ProductService._save_file(file)
        
        product = ProductRepository.update_product(db, product_id, product_data)
        if not product:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        return product

    @staticmethod
    def delete_product(db: Session, product_id: int):
        success = ProductRepository.delete_product(db, product_id)
        if not success:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        return {"message": "Producto eliminado exitosamente"}
    
    @staticmethod
    def upload_product_image(db: Session, product_id: int, file: UploadFile):
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="El archivo debe ser una imagen")

        product = ProductRepository.get_product_by_id(db, product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        os.makedirs("static/images", exist_ok=True)
        file_location = f"static/images/{product_id}_{file.filename}"
        
        with open(file_location, "wb+") as file_object:
            shutil.copyfileobj(file.file, file_object)
            
        image_url = f"/{file_location}" 
        
        return ProductRepository.update_product(
            db, 
            product_id, 
            ProductUpdate(image_url=image_url)
        )