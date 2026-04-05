# Import tất cả models vào đây để Alembic có thể phát hiện
# và tạo migration tự động.
from app.db.database import Base  # noqa: F401
from app.models.user import User  # noqa: F401
from app.models.product import Product  # noqa: F401
from app.models.order import Order, OrderItem  # noqa: F401
