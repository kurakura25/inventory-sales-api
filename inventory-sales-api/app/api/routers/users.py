from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, get_current_active_user, check_roles
from app.crud import crud_user
from app.models.user import User, UserRole
from app.schemas.user import UserCreate, UserUpdate, UserResponse

router = APIRouter()


@router.get("/me", response_model=UserResponse)
def read_current_user(current_user: User = Depends(get_current_active_user)):
    """Lấy thông tin user đang đăng nhập."""
    return current_user


@router.get("/", response_model=List[UserResponse])
def read_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    _: User = Depends(check_roles(UserRole.admin, UserRole.manager)),
):
    """Lấy danh sách tất cả nhân sự. Chỉ admin/manager."""
    return crud_user.get_users(db, skip=skip, limit=limit)


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    user_in: UserCreate,
    db: Session = Depends(get_db),
    _: User = Depends(check_roles(UserRole.admin)),
):
    """Tạo tài khoản nhân sự mới. Chỉ admin."""
    if crud_user.get_user_by_email(db, email=user_in.email):
        raise HTTPException(status_code=400, detail="Email đã được sử dụng")
    return crud_user.create_user(db, user_in=user_in)


@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_in: UserUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(check_roles(UserRole.admin)),
):
    """Cập nhật thông tin nhân sự. Chỉ admin."""
    db_user = crud_user.get_user(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Không tìm thấy người dùng")
    return crud_user.update_user(db, db_user=db_user, user_in=user_in)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(check_roles(UserRole.admin)),
):
    """Xoá tài khoản nhân sự. Chỉ admin."""
    db_user = crud_user.delete_user(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="Không tìm thấy người dùng")
