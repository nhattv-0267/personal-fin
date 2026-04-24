# Personal Finance FastAPI Backend

## Yêu cầu hệ thống
- Python 3.9+
- pip
- (Khuyến nghị) Tạo virtualenv hoặc sử dụng venv/conda

## Cài đặt
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Khởi động server FastAPI (dev)

```bash
# KHỞI ĐỘNG ĐÚNG CÁCH (bảo đảm không lỗi ModuleNotFoundError: No module named 'app')
cd backend
source .venv/bin/activate
export PYTHONPATH=backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
- Server mặc định chạy tại: http://127.0.0.1:8000
- Tài liệu API: http://127.0.0.1:8000/docs

**Lưu ý:**
- Nếu gặp lỗi `ModuleNotFoundError: No module named 'app'`, hãy chắc chắn bạn đang ở đúng thư mục `backend` khi chạy lệnh uvicorn và đã đặt biến môi trường `PYTHONPATH=backend`.
- Luôn kích hoạt môi trường ảo `.venv` trước khi chạy server để đảm bảo đúng package.

## Chạy test và kiểm tra coverage
```bash
# Chạy toàn bộ test
PYTHONPATH=backend pytest --cov=backend/app/api --cov-report=term-missing -v

# Chạy test riêng cho 1 file
PYTHONPATH=backend pytest backend/tests/test_user_api.py -v
```

## Build (nếu cần đóng gói)
- Dự án backend là Python thuần, không cần build. Nếu đóng gói Docker:
```bash
docker build -t my-finance-backend .
```

## Lưu ý
- Mỗi lần chạy test sẽ tạo DB SQLite tạm thời, không ảnh hưởng dữ liệu thật.
- Để đổi cấu hình DB, sửa biến môi trường hoặc file `app/db/session.py`.
- Để phát triển API mới, thêm vào thư mục `app/api/` và bổ sung test tương ứng trong `backend/tests/`.

## Liên hệ
- Mọi thắc mắc hoặc lỗi, vui lòng liên hệ nhóm phát triển.
