def test_forgot_password_user_not_found(client):
    res = client.post("/users/forgot-password", json={"email": "notfound999@example.com"})
    assert res.status_code == 200 or res.status_code == 404
    # Accept both: always success (dummy) or 404 if real check


def test_register_duplicate_email(client):
    email = "dupuser@example.com"
    password = "Test1234!"
    res = client.post("/users/register", json={"email": email, "password": password})
    assert res.status_code == 200
    res = client.post("/users/register", json={"email": email, "password": password})
    assert res.status_code == 400
    assert "Email already registered" in res.text

def test_login_wrong_password(client):
    email = "wrongpass@example.com"
    password = "Test1234!"
    res = client.post("/users/register", json={"email": email, "password": password})
    assert res.status_code == 200
    res = client.post("/users/login", json={"email": email, "password": "WrongPass!"})
    assert res.status_code == 401
    assert "Incorrect email or password" in res.text

def test_change_password_wrong_old(client):
    email = "changepass@example.com"
    password = "Test1234!"
    res = client.post("/users/register", json={"email": email, "password": password})
    assert res.status_code == 200
    res = client.post("/users/login", json={"email": email, "password": password})
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    res = client.post("/users/change-password", json={"old_password": "WrongOld!", "new_password": "Newpass123!"}, headers=headers)
    assert res.status_code == 401
    assert "Incorrect old password" in res.text

def test_get_me_user_not_found(client):
    # Simulate user not found by deleting user after login
    email = "notfound@example.com"
    password = "Test1234!"
    res = client.post("/users/register", json={"email": email, "password": password})
    assert res.status_code == 200
    res = client.post("/users/login", json={"email": email, "password": password})
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    # Directly delete user from DB
    import importlib, sys
    importlib.reload(sys.modules['app.db.session'])
    dbsession = sys.modules['app.db.session']
    # Import User model from app.db.models
    import importlib as _importlib
    models = _importlib.import_module('app.db.models')
    db = dbsession.SessionLocal()
    db.query(models.User).filter_by(email=email).delete()
    db.commit()
    db.close()
    res = client.get("/users/me", headers=headers)
    assert res.status_code == 401
    assert "User not found" in res.text

import os
import pytest
os.environ["APP_ENV"] = "test"

@pytest.fixture()
def client(request):
    import pathlib
    import uuid
    import tempfile
    db_name = f"test_app_{os.getpid()}_{uuid.uuid4().hex}.db"
    db_path = pathlib.Path(tempfile.gettempdir()) / db_name
    os.environ["TEST_DB_PATH"] = str(db_path)
    if db_path.exists():
        db_path.unlink()
    # Tạo file rỗng với quyền ghi để tránh lỗi readonly
    import importlib
    import sys
    modules_to_reload = [
        'app.db.models',
        'app.db.session',
        'app.schemas.user',
        'app.api.user',
        'app.main',
    ]
    for mod in modules_to_reload:
        if mod not in sys.modules:
            importlib.import_module(mod)
        importlib.reload(sys.modules[mod])
    dbsession = sys.modules['app.db.session']
    dbsession.init_db()
    appmod = sys.modules['app.main']
    from fastapi.testclient import TestClient
    test_client = TestClient(appmod.app)
    yield test_client
    # Dispose engine để giải phóng lock trước khi xóa file DB
    if hasattr(dbsession, 'engine'):
        dbsession.engine.dispose()
    if db_path.exists():
        db_path.unlink()


USER_EMAIL_1 = "testuser1@example.com"
USER_EMAIL_2 = "testuser2@example.com"
USER_PASS = "Test1234!"


def test_register_login_getme_change_password(client):
    # Đăng ký user mới
    res = client.post("/users/register", json={"email": USER_EMAIL_1, "password": USER_PASS})
    assert res.status_code == 200, res.text
    user = res.json()
    assert user["email"] == USER_EMAIL_1
    # Đăng nhập lấy token
    res = client.post("/users/login", json={"email": USER_EMAIL_1, "password": USER_PASS})
    assert res.status_code == 200, res.text
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    # Lấy thông tin cá nhân
    res = client.get("/users/me", headers=headers)
    assert res.status_code == 200, res.text
    assert res.json()["email"] == USER_EMAIL_1
    # Đổi mật khẩu
    new_pass = "Newpass123!"
    res = client.post("/users/change-password", json={"old_password": USER_PASS, "new_password": new_pass}, headers=headers)
    assert res.status_code == 200, res.text
    # Đăng nhập với mật khẩu mới
    res = client.post("/users/login", json={"email": USER_EMAIL_1, "password": new_pass})
    assert res.status_code == 200, res.text
    # Đăng nhập với mật khẩu cũ phải thất bại
    res = client.post("/users/login", json={"email": USER_EMAIL_1, "password": USER_PASS})
    assert res.status_code == 401, res.text
    assert "Incorrect email or password" in res.text

def test_forgot_password(client):
    # Đăng ký user trước khi test forgot password
    res = client.post("/users/register", json={"email": USER_EMAIL_2, "password": USER_PASS})
    assert res.status_code == 200, res.text
    # Gửi yêu cầu quên mật khẩu
    res = client.post("/users/forgot-password", json={"email": USER_EMAIL_2})
    assert res.status_code == 200, res.text
    assert "Password reset instructions" in res.json()["message"]
