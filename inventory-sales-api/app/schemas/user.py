from typing import Optional
from pydantic import BaseModel, EmailStr
from app.models.user import UserRole


# --- Schema dùng để tạo user mới ---
class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: UserRole = UserRole.staff


# --- Schema dùng để cập nhật thông tin user ---
class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None


# --- Schema trả về cho client (KHÔNG có password) ---
class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: UserRole
    is_active: bool

    class Config:
        from_attributes = True


# --- Schema dùng cho form đăng nhập ---
class UserLogin(BaseModel):
    email: EmailStr
    password: str
