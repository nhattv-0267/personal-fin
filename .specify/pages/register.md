# Thiết kế giao diện trang Đăng ký

## Mục tiêu
- Cho phép người dùng đăng ký tài khoản mới.
- Giao diện hiện đại, thân thiện, nổi bật nút đăng ký.
- Các trường bắt buộc đúng theo bảng user trong database/backend.

## Các trường thông tin
- Email (bắt buộc, định dạng email)
- Mật khẩu (bắt buộc, tối thiểu 6 ký tự)
- Xác nhận mật khẩu (bắt buộc, giống mật khẩu)

> Nếu bảng user có thêm trường nào bắt buộc khác (ví dụ: tên, số điện thoại, ...), cần bổ sung vào form.


## Layout đề xuất
- Giao diện đăng ký là phẳng, không có sidebar trái/phải, không có header/footer phức tạp khi chưa đăng nhập.
- Form nằm giữa màn hình, bo góc, bóng nhẹ, padding lớn.
- Tiêu đề lớn: "Đăng ký tài khoản mới"
- Các input có icon minh họa, label rõ ràng, spacing hợp lý.
- Nút "Đăng ký" màu xanh (primary), lớn, căn giữa, loading khi submit.
- Có link chuyển sang trang đăng nhập bên dưới.
- Hiển thị lỗi rõ ràng nếu có.

## Pseudo UI

```
+-----------------------------------------+
|           Đăng ký tài khoản mới         |
|                                         |
|  [icon] Email:         [___________]    |
|  [icon] Mật khẩu:      [___________]    |
|  [icon] Xác nhận MK:   [___________]    |
|                                         |
|         [  Đăng ký  ] (primary)         |
|                                         |
|   Đã có tài khoản? [Đăng nhập]          |
|                                         |
|   [Hiển thị lỗi nếu có]                 |
+-----------------------------------------+
```

## Hành vi
- Validate các trường trước khi gửi (email hợp lệ, mật khẩu đủ mạnh, xác nhận đúng).
- Khi submit, gọi API đăng ký, loading khi chờ phản hồi.
- Nếu thành công: chuyển sang dashboard hoặc trang đăng nhập.
- Nếu lỗi: hiển thị thông báo lỗi rõ ràng.

## Màu sắc & style
- Theo phối màu Material (primary xanh dương, accent vàng/cam nhạt).
- Card trắng, bóng nhẹ, input bo góc.
- Nút đăng ký nổi bật, full width, bo tròn nhẹ.

## Ghi chú
- Có thể mở rộng thêm các trường khác nếu bảng user có.
- Đảm bảo UX tốt trên mobile và desktop.
