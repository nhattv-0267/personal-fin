# Phân tích & Đặc tả Database cho ứng dụng quản lý thu/chi cá nhân

## 1. Thiết kế bảng dữ liệu

### 1.1. Bảng users
| Trường         | Kiểu dữ liệu   | Độ dài | Mô tả                                  |
|---------------|---------------|--------|----------------------------------------|
| id            | INTEGER       |        | Khóa chính, tự tăng                    |
| email         | VARCHAR       | 255    | Email người dùng, duy nhất             |
| password_hash | VARCHAR       | 255    | Hash mật khẩu                          |
| created_at    | DATETIME      |        | Thời điểm tạo                          |
| updated_at    | DATETIME      |        | Thời điểm cập nhật                     |

### 1.2. Bảng categories
| Trường      | Kiểu dữ liệu   | Độ dài | Mô tả                                  |
|-------------|---------------|--------|----------------------------------------|
| id          | INTEGER       |        | Khóa chính, tự tăng                    |
| name        | VARCHAR       | 100    | Tên danh mục                           |
| type        | VARCHAR       | 20     | Loại: income/expense                   |
| user_id     | INTEGER       |        | Khóa ngoại tới users                   |
| created_at  | DATETIME      |        | Thời điểm tạo                          |
| updated_at  | DATETIME      |        | Thời điểm cập nhật                     |

### 1.3. Bảng transactions
| Trường      | Kiểu dữ liệu   | Độ dài | Mô tả                                  |
|-------------|---------------|--------|----------------------------------------|
| id          | INTEGER       |        | Khóa chính, tự tăng                    |
| amount      | DECIMAL(12,2) |        | Số tiền                                |
| type        | VARCHAR       | 20     | Loại: income/expense                   |
| date        | DATE          |        | Ngày giao dịch                         |
| description | VARCHAR       | 255    | Mô tả giao dịch                        |
| category_id | INTEGER       |        | Khóa ngoại tới categories              |
| user_id     | INTEGER       |        | Khóa ngoại tới users                   |
| created_at  | DATETIME      |        | Thời điểm tạo                          |
| updated_at  | DATETIME      |        | Thời điểm cập nhật                     |

---

## 2. Đặc tả API CRUD (chuẩn RESTful)

### 2.1. Users
- Đăng ký: `POST /api/users/register`
- Đăng nhập: `POST /api/users/login`
- Quên mật khẩu: `POST /api/users/forgot-password`
- Đổi mật khẩu: `POST /api/users/change-password`
- Lấy thông tin cá nhân: `GET /api/users/me`

### 2.2. Categories
- Tạo mới: `POST /api/categories`
- Lấy danh sách: `GET /api/categories`
- Lấy chi tiết: `GET /api/categories/{id}`
- Cập nhật: `PUT /api/categories/{id}`
- Xóa: `DELETE /api/categories/{id}`

### 2.3. Transactions
- Tạo mới: `POST /api/transactions`
- Lấy danh sách: `GET /api/transactions`
- Lấy chi tiết: `GET /api/transactions/{id}`
- Cập nhật: `PUT /api/transactions/{id}`
- Xóa: `DELETE /api/transactions/{id}`

### 2.4. Dashboard & Báo cáo
- Tổng hợp thu/chi: `GET /api/dashboard/summary?from=YYYY-MM-DD&to=YYYY-MM-DD`
- Biểu đồ phân bổ theo category: `GET /api/dashboard/category-stats?from=YYYY-MM-DD&to=YYYY-MM-DD`
- Giao dịch gần nhất: `GET /api/dashboard/recent`

### 2.5. Export CSV
- Xuất giao dịch: `GET /api/transactions/export?from=YYYY-MM-DD&to=YYYY-MM-DD&category_id=...`

---

## 3. Ghi chú
- Tất cả các API (trừ đăng ký, đăng nhập, quên mật khẩu) đều yêu cầu xác thực (token/JWT).
- Các trường VARCHAR lấy độ dài mặc định phổ biến, có thể điều chỉnh khi triển khai thực tế.
- Các bảng đều có trường created_at, updated_at để phục vụ audit.
- Các API GET danh sách hỗ trợ filter theo user, category, type, ngày, tìm kiếm mô tả.
