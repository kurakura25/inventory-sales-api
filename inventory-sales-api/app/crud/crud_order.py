from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.order import Order, OrderItem, OrderStatus
from app.models.product import Product


class OrderItemIn:
    product_id: int
    quantity: int


def get_order(db: Session, order_id: int) -> Optional[Order]:
    return db.query(Order).filter(Order.id == order_id).first()


def get_orders(db: Session, skip: int = 0, limit: int = 100) -> List[Order]:
    return db.query(Order).offset(skip).limit(limit).all()


def get_orders_by_user(db: Session, user_id: int) -> List[Order]:
    return db.query(Order).filter(Order.created_by == user_id).all()


def create_order(db: Session, user_id: int, items: List[dict]) -> Order:
    """
    Tạo đơn hàng mới.
    items: list of {"product_id": int, "quantity": int}
    """
    total = 0.0
    order_items = []

    for item in items:
        product: Optional[Product] = db.query(Product).filter(
            Product.id == item["product_id"]
        ).first()

        if not product or product.stock_quantity < item["quantity"]:
            raise ValueError(
                f"Sản phẩm ID {item['product_id']} không đủ hàng hoặc không tồn tại."
            )

        unit_price = product.price
        total += unit_price * item["quantity"]

        # Trừ tồn kho
        product.stock_quantity -= item["quantity"]

        order_items.append(
            OrderItem(
                product_id=product.id,
                quantity=item["quantity"],
                unit_price=unit_price,
            )
        )

    db_order = Order(
        created_by=user_id,
        total_amount=total,
        items=order_items,
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order


def update_order_status(db: Session, db_order: Order, status: OrderStatus) -> Order:
    db_order.status = status
    db.commit()
    db.refresh(db_order)
    return db_order
