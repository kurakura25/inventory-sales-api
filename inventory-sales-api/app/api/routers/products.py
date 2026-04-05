from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_db, check_roles, get_current_active_user
from app.crud import crud_product
from app.models.user import User, UserRole
from app.schemas.product import ProductCreate, ProductUpdate, ProductUpdateStock, ProductResponse

router = APIRouter()


@router.get("/", response_model=List[ProductResponse])
def read_products(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_active_user),
):
    """Lấy danh sách sản phẩm. Tất cả nhân viên đã đăng nhập."""
    return crud_product.get_products(db, skip=skip, limit=limit)


@router.get("/{product_id}", response_model=ProductResponse)
def read_product(
    product_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_active_user),
):
    """Lấy chi tiết một sản phẩm."""
    product = crud_product.get_product(db, product_id=product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm")
    return product


@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    product_in: ProductCreate,
    db: Session = Depends(get_db),
    _: User = Depends(check_roles(UserRole.admin, UserRole.manager)),
):
    """Tạo sản phẩm mới. Chỉ admin/manager."""
    if crud_product.get_product_by_sku(db, sku=product_in.sku):
        raise HTTPException(status_code=400, detail="Mã SKU đã tồn tại")
    return crud_product.create_product(db, product_in=product_in)


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_in: ProductUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(check_roles(UserRole.admin, UserRole.manager)),
):
    """Cập nhật thông tin sản phẩm. Chỉ admin/manager."""
    db_product = crud_product.get_product(db, product_id=product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm")
    return crud_product.update_product(db, db_product=db_product, product_in=product_in)


@router.patch("/{product_id}/stock", response_model=ProductResponse)
def update_stock(
    product_id: int,
    stock_in: ProductUpdateStock,
    db: Session = Depends(get_db),
    _: User = Depends(check_roles(UserRole.admin, UserRole.manager)),
):
    """Điều chỉnh tồn kho (nhập/xuất). Chỉ admin/manager."""
    db_product = crud_product.get_product(db, product_id=product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm")
    if db_product.stock_quantity + stock_in.quantity_delta < 0:
        raise HTTPException(status_code=400, detail="Số lượng tồn kho không đủ")
    return crud_product.update_stock(db, db_product=db_product, stock_in=stock_in)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(check_roles(UserRole.admin)),
):
    """Xoá sản phẩm. Chỉ admin."""
    if not crud_product.delete_product(db, product_id=product_id):
        raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm")
