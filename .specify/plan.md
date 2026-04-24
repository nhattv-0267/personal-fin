# Kế hoạch triển khai spec.md cho ứng dụng quản lý thu/chi cá nhân

## 1. Tổng quan công nghệ
- Backend: Python (FastAPI)
- Database: SQLite (hạn mức < 100 user)
- API: Chuẩn RESTful cho CRUD và báo cáo
- Frontend: Vue 3 + Vuetify

---

## 2. Các task chính

### 2.1. Thiết kế Database
- [ ] Xác định các bảng dữ liệu chính
- [ ] Xác định quan hệ giữa các bảng
- [ ] Thiết kế sơ đồ ERD
- [ ] Viết migration script tạo bảng

#### 2.1.1. Các bảng dữ liệu dự kiến
- users: Thông tin người dùng
- categories: Danh mục thu/chi
- transactions: Giao dịch thu/chi

#### 2.1.2. Quan hệ giữa các bảng
- Mỗi transaction thuộc về 1 user (user_id)
- Mỗi transaction thuộc về 1 category (category_id)
- Mỗi category thuộc về 1 user (user_id)

#### 2.1.3. Mô tả sơ bộ các bảng
- users: id, email, password_hash, created_at, updated_at
- categories: id, name, type (income/expense), user_id, created_at, updated_at
- transactions: id, amount, type (income/expense), date, description, category_id, user_id, created_at, updated_at

### 2.2. Phân tích thiết kế database
- [ ] Phân tích chi tiết các trường, kiểu dữ liệu, ràng buộc
- [ ] Xác định chỉ mục (index) cần thiết
- [ ] Đảm bảo tính toàn vẹn dữ liệu (foreign key, unique, ...)

### 2.3. Xây dựng Backend (FastAPI)
- [ ] Khởi tạo project FastAPI
- [ ] Cấu hình kết nối SQLite
- [ ] Xây dựng model ORM (SQLAlchemy/Pydantic)
- [ ] Xây dựng API cho các chức năng:
    - Đăng ký, đăng nhập, quên mật khẩu
    - CRUD category
    - CRUD transaction
    - Dashboard báo cáo
    - Export CSV
- [ ] Viết test cho API (pytest)

### 2.4. Xây dựng Frontend (Vue3 + Vuetify)
- [ ] Khởi tạo project Vue3
- [ ] Cài đặt Vuetify
- [ ] Thiết kế layout tổng thể
- [ ] Xây dựng các trang:
    - Đăng nhập/Đăng ký/Quên mật khẩu
    - Dashboard
    - Quản lý giao dịch
    - Quản lý category
    - Tìm kiếm, lọc, export CSV
- [ ] Viết test giao diện (unit/component test)

### 2.5. Kiểm thử & Triển khai
- [ ] Viết test end-to-end
- [ ] Đóng gói, hướng dẫn chạy local

---

## 3. Task tiếp theo
- Phân tích thiết kế database chi tiết dựa trên các bảng và quan hệ đã liệt kê ở trên.

---

## 4. Đề xuất cấu trúc thư mục dự án

### Backend (FastAPI)
```
backend/
├── app/
│   ├── api/                # Các route/API endpoints
│   ├── core/               # Cấu hình, bảo mật, settings
│   ├── crud/               # Các hàm thao tác DB (CRUD)
│   ├── db/                 # Models, migration, session
│   ├── schemas/            # Pydantic schemas
│   ├── services/           # Xử lý nghiệp vụ
│   ├── utils/              # Tiện ích chung
│   └── main.py             # Điểm khởi động FastAPI
├── tests/                  # Unit test, integration test
├── requirements.txt        # Danh sách package Python
└── README.md
```

### Frontend (Vue3 + Vuetify)
```
frontend/
├── public/
├── src/
│   ├── assets/
│   ├── components/         # Các component dùng lại
│   ├── views/              # Các trang chính (Dashboard, Login, ...)
│   ├── router/             # Định tuyến
│   ├── store/              # State management (Pinia/Vuex)
│   ├── services/           # Gọi API backend
│   ├── utils/              # Tiện ích chung
│   └── App.vue
├── tests/                  # Unit/component test
├── package.json
└── README.md
```
