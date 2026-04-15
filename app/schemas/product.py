from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from app.schemas.category import CategoryOut
from app.schemas.brand import BrandOut

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None
    sku: str = Field(..., min_length=3, max_length=50)
    price: float = Field(..., gt=0)
    stock: int = Field(default=0, ge=0)
    category_id: Optional[int] = None
    brand_id: Optional[int] = None
    image_url: Optional[str] = None

class ProductOut(BaseModel):
    id: int
    name: str
    description: Optional[str]
    sku: str
    price: float
    stock: int
    is_active: bool
    image_url: Optional[str] = None
    category: Optional[CategoryOut] = None
    brand: Optional[BrandOut] = None

    model_config = ConfigDict(from_attributes=True)

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    sku: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    image_url: Optional[str] = None