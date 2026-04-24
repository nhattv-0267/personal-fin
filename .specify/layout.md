# Gợi ý thiết kế layout tổng thể (Vue3 + Vuetify)

## 1. Tổng quan layout
- Sử dụng Vuetify Grid System để đảm bảo responsive.
- Layout chia 3 cột:
  - **Sidebar trái (Category):**
    - Danh sách category (icon, tên)
    - Nút thêm/sửa/xóa category
    - Có thể ẩn/hiện trên mobile (drawer)
  - **Body (Nội dung chính):**
    - Hiển thị dashboard, danh sách giao dịch, biểu đồ, v.v.
    - Router-view để chuyển đổi giữa các trang (dashboard, transaction, v.v.)
  - **Sidebar phải (Tùy chọn/Thông tin phụ):**
    - Thông tin user, quick actions, filter nâng cao, hoặc quảng cáo/tips
    - Có thể ẩn trên mobile

## 2. Thành phần dùng chung
- **Header:**
  - Logo/app name
  - Nút login/logout, avatar user
  - Menu điều hướng nhanh (dashboard, transaction, export, ...)
- **Footer:**
  - Thông tin bản quyền, link hỗ trợ, social
- **Snackbar/Alert:**
  - Hiển thị thông báo toàn cục (success, error, ...)

## 3. Responsive
- Sidebar trái chuyển thành drawer trên mobile
- Sidebar phải ẩn trên mobile, hoặc chuyển thành tab/accordion
- Header co lại, menu chuyển thành icon (hamburger)
- Body chiếm toàn bộ chiều rộng trên mobile

## 4. Gợi ý UX/UI
- Sử dụng màu sắc nhẹ nhàng, dễ nhìn (theo Vuetify theme)
- Icon rõ ràng cho từng category và action
- Hỗ trợ dark mode
- Giữ layout đơn giản, dễ mở rộng thêm các module mới

## 5. Đề xuất thư mục
- src/layouts/MainLayout.vue (layout tổng)
- src/components/Header.vue
- src/components/Footer.vue
- src/components/SidebarLeft.vue
- src/components/SidebarRight.vue


## 6. Đề xuất router & bảo vệ route
- Trang /login là trang mặc định đầu tiên khi end-user truy cập app.
- Các trang liên quan user như /dashboard, /categories, /transactions, /export đều yêu cầu phải đăng nhập thành công mới truy cập được (route guard).
- Nếu chưa đăng nhập, truy cập các trang này sẽ tự động chuyển về /login.

## 7. Layout khi chưa đăng nhập
- Khi chưa đăng nhập, các trang như /login, /register sẽ có giao diện phẳng, chỉ hiển thị form ở giữa, không có sidebar trái/phải, không có header/footer phức tạp.
- Sau khi đăng nhập thành công, layout tổng thể sẽ có header, sidebar trái/phải, footer như mô tả ở trên.

---
Bạn có thể mở rộng thêm các widget nhỏ ở sidebar phải (thống kê nhanh, tips, v.v.) hoặc thêm breadcrumb cho body nếu cần.
