---

## 1. Mục tiêu sản phẩm

Xây dựng ứng dụng quản lý tài chính cá nhân, cho phép người dùng:
- Tạo các giao dịch thu/chi (Transactions)
- Gắn nhãn phân loại (Category) cho từng giao dịch
- Xem báo cáo tổng quan (Dashboard) theo ngày, tuần, tháng
- Lọc, tìm kiếm giao dịch
- Xuất dữ liệu giao dịch ra file CSV

---

## 2. Đối tượng sử dụng

- Người dùng cá nhân muốn quản lý chi tiêu, thu nhập cá nhân.

---

## 3. Tính năng chính
### 3.0. Quản lý người dùng (Authentication)
- Đăng ký tài khoản người dùng mới (Sign up/Register).
- Đăng nhập (Login) và đăng xuất (Logout).
- Quên mật khẩu (Forgot password): Cho phép người dùng đặt lại mật khẩu qua email hoặc phương thức xác thực khác.

### 3.1. Quản lý giao dịch (Transactions)
- Thêm giao dịch mới: số tiền, loại (thu/chi), ngày, mô tả, category.
- Sửa/xóa giao dịch.
- Danh sách giao dịch có thể lọc theo ngày, tuần, tháng, category, loại (thu/chi), tìm kiếm theo mô tả.

### 3.2. Quản lý phân loại (Category)
- Thêm/sửa/xóa category.
- Mỗi giao dịch phải gắn với một category.

### 3.3. Dashboard báo cáo
- Thống kê tổng thu, tổng chi, số dư theo ngày/tuần/tháng.
- Biểu đồ phân bổ chi tiêu theo category.
- Hiển thị danh sách giao dịch gần nhất.

### 3.4. Tìm kiếm & lọc
- Tìm kiếm giao dịch theo mô tả, category, khoảng thời gian, loại (thu/chi).

### 3.5. Xuất CSV
- Cho phép export danh sách giao dịch đã lọc ra file CSV.

---

## 4. Yêu cầu giao diện (UI/UX)

- Giao diện hiện đại, dễ sử dụng.
- Trang Dashboard tổng quan.
- Trang quản lý giao dịch (danh sách, thêm/sửa/xóa).
- Trang quản lý category.
- Bộ lọc và tìm kiếm trực quan.
- Nút export CSV dễ truy cập.

---

## 5. Yêu cầu kỹ thuật

- Frontend: React/Vue/Angular hoặc framework hiện đại.
- Backend: Node.js/Express, Python (FastAPI/Django), hoặc tương đương.
- Database: SQLite/PostgreSQL/MySQL (ưu tiên SQLite cho MVP).
- API RESTful cho các chức năng CRUD và báo cáo.
- Hỗ trợ export CSV phía backend hoặc frontend.
- Đảm bảo bảo mật cơ bản (chỉ người dùng của mình xem được dữ liệu).

---

## 6. Phạm vi MVP

- Đăng ký tài khoản, đăng nhập, đăng xuất, quên mật khẩu đơn giản (có thể chỉ cần local/session, không cần xác thực phức tạp).
- Quản lý giao dịch, category, dashboard, lọc/tìm kiếm, export CSV.

---

Nếu bạn cần chi tiết về từng API, UI mockup, hoặc flow cụ thể, hãy yêu cầu thêm!
