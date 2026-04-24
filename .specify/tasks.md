# Checklist triển khai ứng dụng quản lý thu/chi cá nhân

## 1. Thiết kế Database
- [ ] Xác định các bảng dữ liệu chính (users, categories, transactions)
  - **Done:** Có danh sách bảng, mô tả trường, quan hệ rõ ràng, lưu vào tài liệu.
- [ ] Thiết kế sơ đồ ERD
  - **Done:** Có sơ đồ ERD thể hiện quan hệ các bảng, lưu file hình hoặc mô tả text.
- [ ] Viết migration script tạo bảng
  - **Done:** Có file migration (SQLAlchemy hoặc raw SQL), chạy tạo được bảng trên SQLite.

## 2. Phân tích thiết kế database chi tiết
- [ ] Phân tích chi tiết các trường, kiểu dữ liệu, ràng buộc
  - **Done:** Có mô tả chi tiết từng trường, kiểu dữ liệu, ràng buộc unique, not null, foreign key.
- [ ] Xác định chỉ mục (index) cần thiết
  - **Done:** Có chỉ mục cho các trường truy vấn nhiều (user_id, category_id).
- [ ] Đảm bảo tính toàn vẹn dữ liệu (foreign key, unique, ...)
  - **Done:** Migration tạo đủ các ràng buộc, kiểm tra tạo bảng thành công.

## 3. Xây dựng Backend (FastAPI)
- [ ] Khởi tạo project FastAPI
  - **Done:** Có cấu trúc thư mục chuẩn, chạy được server mẫu.
- [ ] Cấu hình kết nối SQLite
  - **Done:** Kết nối được database, tạo bảng thành công.
- [ ] Xây dựng model ORM (SQLAlchemy/Pydantic)
  - **Done:** Có model cho users, categories, transactions, test tạo/lấy dữ liệu thành công.
- [ ] Tạo API users (tham khảo api-spec.md)
  - **Done:** Đăng ký, đăng nhập, quên mật khẩu, đổi mật khẩu, lấy thông tin cá nhân hoạt động đúng, trả về mã lỗi hợp lý.
- [ ] Tạo API categories (tham khảo api-spec.md)
  - **Done:** CRUD category, kiểm tra phân quyền user, validate dữ liệu.
- [ ] Tạo API transactions (tham khảo api-spec.md)
  - **Done:** CRUD transaction, filter, validate dữ liệu, phân quyền user.
- [ ] Tạo API dashboard & báo cáo
  - **Done:** Tổng hợp thu/chi, thống kê theo category, trả về đúng dữ liệu.
- [ ] Tạo API export CSV
  - **Done:** Xuất file CSV đúng filter, đúng format, kiểm tra tải file thành công.
- [ ] Viết test cho API (pytest)
  - **Done:** Có test cho các API chính, pass >80% test case.

## 4. Xây dựng Frontend (Vue3 + Vuetify)
- [ ] Khởi tạo project Vue3
  - **Done:** Chạy được app mẫu, cấu trúc thư mục rõ ràng.
- [ ] Cài đặt Vuetify
  - **Done:** Vuetify hoạt động, có theme cơ bản.
- [ ] Thiết kế layout tổng thể, responsive
  - **Done:** Layout dashboard, sidebar, header, mobile friendly.
- [ ] Xây dựng trang đăng nhập/đăng ký/quên mật khẩu
  - **Done:** Form hoạt động, validate, kết nối API, xử lý lỗi.
- [ ] Xây dựng trang dashboard
  - **Done:** Hiển thị tổng quan thu/chi, biểu đồ, giao dịch gần nhất.
- [ ] Xây dựng trang quản lý giao dịch
  - **Done:** Danh sách, thêm/sửa/xóa, filter, tìm kiếm, phân trang.
- [ ] Xây dựng trang quản lý category
  - **Done:** Danh sách, thêm/sửa/xóa, validate, phân quyền.
- [ ] Xây dựng chức năng tìm kiếm, lọc, export CSV
  - **Done:** Filter giao dịch, export đúng dữ liệu, tải file thành công.
- [ ] Viết test giao diện (unit/component test)
  - **Done:** Có test cho các component chính, pass >80% test case.

## 5. Kiểm thử & Triển khai
- [ ] Viết test end-to-end
  - **Done:** Có test E2E cho flow chính, pass >80% test case.
- [ ] Đóng gói, hướng dẫn chạy local
  - **Done:** Có README hướng dẫn cài đặt, chạy thử được cả backend và frontend.
