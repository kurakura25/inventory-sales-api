# Inventory & Sales API

API quản lý kho hàng và bán hàng xây dựng bằng **FastAPI** + **SQLAlchemy** + **PostgreSQL**.

## Tính năng

- 🔐 **Xác thực JWT** – Đăng nhập, phân quyền theo role (admin / manager / staff)
- 👤 **Quản lý nhân sự** – CRUD tài khoản người dùng
- 📦 **Quản lý sản phẩm & kho hàng** – CRUD sản phẩm, nhập/xuất kho
- 🛒 **Quản lý đơn hàng** – Tạo đơn, tự động trừ tồn kho, cập nhật trạng thái

## Cấu trúc thư mục

```
inventory-sales-api/
├── app/
│   ├── api/
│   │   ├── dependencies.py   # get_db, get_current_user, check_roles
│   │   └── routers/          # auth, users, products, orders
│   ├── core/
│   │   ├── config.py         # Cấu hình từ .env
│   │   └── security.py       # Hash password, tạo/giải mã JWT
│   ├── crud/                 # Logic thao tác DB
│   ├── db/
│   │   ├── database.py       # Engine & SessionLocal
│   │   └── base.py           # Tổng hợp models cho Alembic
│   ├── models/               # SQLAlchemy models
│   ├── schemas/              # Pydantic schemas
│   └── main.py               # Điểm vào ứng dụng
├── alembic/                  # Lịch sử migration
├── .env                      # Biến môi trường (không commit!)
├── alembic.ini
└── requirements.txt
```

## Cài đặt & Chạy

### 1. Tạo môi trường ảo và cài thư viện

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

### 2. Cấu hình biến môi trường

Sửa file `.env`:
```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/inventory_db
JWT_SECRET_KEY=your-super-secret-key
```

### 3. Khởi tạo database với Alembic

```bash
alembic init alembic
# Sửa alembic/env.py để dùng DATABASE_URL từ config.py
alembic revision --autogenerate -m "initial"
alembic upgrade head
```

### 4. Chạy server

```bash
uvicorn app.main:app --reload
```

Mở trình duyệt: **http://localhost:8000/docs** để xem Swagger UI.

## Phân quyền

| Role    | Quyền hạn                                           |
|---------|-----------------------------------------------------|
| admin   | Toàn quyền (CRUD users, products, orders)           |
| manager | Xem users, CRUD products, cập nhật trạng thái order |
| staff   | Xem products, tạo và xem đơn hàng của mình          |

## API Endpoints

| Method | Endpoint                         | Mô tả                         |
|--------|----------------------------------|-------------------------------|
| POST   | `/api/v1/auth/login`             | Đăng nhập, nhận JWT           |
| GET    | `/api/v1/users/me`               | Thông tin user hiện tại       |
| GET    | `/api/v1/users/`                 | Danh sách nhân sự             |
| POST   | `/api/v1/users/`                 | Tạo nhân sự mới               |
| GET    | `/api/v1/products/`              | Danh sách sản phẩm            |
| POST   | `/api/v1/products/`              | Tạo sản phẩm                  |
| PATCH  | `/api/v1/products/{id}/stock`    | Điều chỉnh tồn kho            |
| GET    | `/api/v1/orders/`                | Danh sách đơn hàng            |
| POST   | `/api/v1/orders/`                | Tạo đơn hàng mới              |
| PATCH  | `/api/v1/orders/{id}/status`     | Cập nhật trạng thái đơn hàng  |
