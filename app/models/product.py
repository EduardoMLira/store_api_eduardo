
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    price: float = Field(..., gt=0)
    description: Optional[str] = Field(default=None, max_length=500)


class ProductCreate(ProductBase):
    """Modelo de entrada para criação de produto."""
    pass


class ProductUpdate(BaseModel):
    """Modelo para atualização parcial de produto (PATCH)."""

    name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    price: Optional[float] = Field(default=None, gt=0)
    description: Optional[str] = Field(default=None, max_length=500)


class ProductInDB(ProductBase):
    id: str
    created_at: datetime
    updated_at: datetime


class ProductOut(ProductInDB):
    """Modelo de saída retornado pela API."""
    pass
