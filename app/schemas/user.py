from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None
    phone: Optional[str] = None
    birth_year: int = Field(..., ge=1900, le=2026)
    is_b2b: bool = False 

class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: Optional[str] = None
    birth_year: Optional[int]
    role: str
    is_b2b: bool
    is_active: bool

    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str