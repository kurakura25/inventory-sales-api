from pydantic import BaseModel
from typing import Optional


class Token(BaseModel):
    """Schema trả về sau khi đăng nhập thành công."""
    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    """Nội dung được giải mã từ JWT."""
    sub: Optional[int] = None   # user_id
    role: Optional[str] = None
