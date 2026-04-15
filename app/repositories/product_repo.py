from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate

class ProductRepository:    
    
    @staticmethod
    def get_products(
        db: Session, 
        skip: int = 0, 
        limit: int = 100, 
        search: str = None,
        category_id: int = None,
        brand_id: int = None
    ):
        query = db.query(Product).filter(Product.is_active == True)
        if search:
            query = query.filter(
                (Product.name.ilike(f"%{search}%")) | 
                (Product.description.ilike(f"%{search}%"))
            )
        if category_id:
            query = query.filter(Product.category_id == category_id)
            
        if brand_id:
            query = query.filter(Product.brand_id == brand_id)

        return query.offset(skip).limit(limit).all()

    @staticmethod
    def get_product_by_id(db: Session, product_id: int):
        return db.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def get_product_by_sku(db: Session, sku: str):
        return db.query(Product).filter(Product.sku == sku).first()

    @staticmethod
    def create_product(db: Session, product_data: ProductCreate):
        db_product = Product(
            name=product_data.name,
            description=product_data.description,
            sku=product_data.sku,
            price=product_data.price,
            stock=product_data.stock,
            category_id=product_data.category_id,
            brand_id=product_data.brand_id,
            image_url=product_data.image_url
        )
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def update_product(db: Session, product_id: int, product_data: ProductUpdate):
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if not db_product:
            return None
        update_data = product_data.model_dump(exclude_unset=True, exclude_none=True)
        for key, value in update_data.items():
            setattr(db_product, key, value)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def delete_product(db: Session, product_id: int):
        db_product = db.query(Product).filter(Product.id == product_id).first()
        if db_product:
            db.delete(db_product)
            db.commit()
            return True
        return False