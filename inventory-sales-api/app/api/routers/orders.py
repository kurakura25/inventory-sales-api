from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, get_current_active_user, check_roles
from app.crud import crud_order
from app.models.user import User, UserRole
from app.models.order import OrderStatus


# --- Inline schemas đặc thù cho order ---
class OrderItemIn(BaseModel):
    product_id: int
    quantity: int


class OrderCreate(BaseModel):
    items: List[OrderItemIn]


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


router = APIRouter()


@router.get("/")
def read_orders(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Admin/Manager: xem tất cả đơn hàng.
    Staff: chỉ xem đơn hàng do mình tạo.
    """
    if current_user.role in (UserRole.admin, UserRole.manager):
        return crud_order.get_orders(db, skip=skip, limit=limit)
    return crud_order.get_orders_by_user(db, user_id=current_user.id)


@router.get("/{order_id}")
def read_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Lấy chi tiết một đơn hàng."""
    order = crud_order.get_order(db, order_id=order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Không tìm thấy đơn hàng")
    # Staff chỉ xem được đơn hàng của mình
    if current_user.role == UserRole.staff and order.created_by != current_user.id:
        raise HTTPException(status_code=403, detail="Không có quyền xem đơn hàng này")
    return order


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_order(
    order_in: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Tạo đơn hàng mới. Tự động trừ tồn kho."""
    items = [item.model_dump() for item in order_in.items]
    try:
        return crud_order.create_order(db, user_id=current_user.id, items=items)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.patch("/{order_id}/status")
def update_order_status(
    order_id: int,
    status_in: OrderStatusUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(check_roles(UserRole.admin, UserRole.manager)),
):
    """Cập nhật trạng thái đơn hàng. Chỉ admin/manager."""
    order = crud_order.get_order(db, order_id=order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Không tìm thấy đơn hàng")
    return crud_order.update_order_status(db, db_order=order, status=status_in.status)
