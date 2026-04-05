from sqlalchemy import Column, Integer, String, Float, Text
from sqlalchemy.orm import relationship

from app.db.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    sku = Column(String(50), unique=True, nullable=False)          # Mã sản phẩm
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False, default=0.0)             # Giá bán
    stock_quantity = Column(Integer, nullable=False, default=0)    # Số lượng tồn kho

    # Quan hệ với các dòng trong đơn hàng
    order_items = relationship("OrderItem", back_populates="product")
