from typing import Optional
from pydantic import BaseModel


# --- Schema tạo sản phẩm mới ---
class ProductCreate(BaseModel):
    name: str
    sku: str
    description: Optional[str] = None
    price: float
    stock_quantity: int = 0


# --- Schema cập nhật thông tin sản phẩm ---
class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None


# --- Schema cập nhật số lượng tồn kho ---
class ProductUpdateStock(BaseModel):
    quantity_delta: int  # Số dương: nhập kho, số âm: xuất kho


# --- Schema trả về cho client ---
class ProductResponse(BaseModel):
    id: int
    name: str
    sku: str
    description: Optional[str]
    price: float
    stock_quantity: int

    class Config:
        from_attributes = True
