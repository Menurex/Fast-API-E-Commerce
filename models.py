from datetime import datetime
from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field, EmailStr, field_validator


class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"
    MODERATOR = "moderator"

class Category(str, Enum):

    ELECTRONICS = "electronics"
    CLOTHING = "clothing"
    BOOKS = "books"
    HOME = "home"
    SPORTS = "sports"

class UserCreate(BaseModel):

    name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    age: int = Field(..., le=120, ge=18)
    role: UserRole

    @field_validator('email')
    @classmethod
    def normalize_email(cls, v: str):
        return v.lower()

class UserUpdate(BaseModel):

    name: Optional[str] = Field(default=None, min_length=3, max_length=100)
    email: Optional[EmailStr] = Field(default=None)
    age: Optional[int] = Field(default=None, le=120, ge=18)
    role: Optional[UserRole] = Field(default=None)

    @field_validator('email')
    @classmethod
    def normalize_email(cls, v: str):
        return v.lower()

class UserResponse(BaseModel):

    id: int
    name: str
    email: str
    age: int
    role: UserRole
    created_at: datetime
    updated_at: datetime

class UserListResponse(BaseModel):

    users: List[UserResponse]
    total: int
    limit: int
    offset: int

class ProductCreate(BaseModel):

    name: str =  Field(..., min_length=3, max_length=100)
    description: str
    price: float= Field(ge=0)
    category: Category
    in_stock: bool
    tags: List[str] = Field(default_factory=list)

    @field_validator("tags")
    @classmethod
    def validate_tags(cls, v: List[str]):
        if len(v) > 10:
            raise ValueError("Cannot have more than 10 tags")
        return v

class ProductUpdate(BaseModel):

    name: Optional[str] = Field(default=None, min_length=3, max_length=100)
    description: Optional[str] = Field(default=None)
    price: Optional[float] = Field(default=None, ge=0)
    category: Optional[str] = Field(default=None)
    in_stock: Optional[bool] = Field(default=None)
    tags: Optional[list] = Field(default=None)

    @field_validator("tags")
    @classmethod
    def validate_tags(cls, v: List[str]):
        if len(v) > 10:
            raise ValueError("Cannot have more than 10 tags")
        return v

class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: float
    category: str
    sku: str
    in_stock: bool
    tags: list
    created_at: datetime
    updated_at: datetime

class ProductListResponse(BaseModel):

    products: List[ProductResponse]
    total: int
    limit: int
    offset: int