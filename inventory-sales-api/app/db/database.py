from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.core.config import settings

# Khởi tạo engine kết nối tới DB
engine = create_engine(
    settings.DATABASE_URL,
    # pool_pre_ping giúp kiểm tra kết nối trước khi dùng
    pool_pre_ping=True,
)

# Factory tạo session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Base class cho tất cả SQLAlchemy Models
class Base(DeclarativeBase):
    pass
