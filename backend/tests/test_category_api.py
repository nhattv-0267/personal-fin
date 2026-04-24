def test_category_user_not_found(client):
    # Simulate user not found in get_current_user
    email = "catnotfound@example.com"
    password = "Test1234!"
    res = client.post("/users/register", json={"email": email, "password": password})
    res = client.post("/users/login", json={"email": email, "password": password})
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    # Delete user directly
    import importlib as _importlib, sys
    dbsession = _importlib.import_module('app.db.session')
    models = _importlib.import_module('app.db.models')
    db = dbsession.SessionLocal()
    db.query(models.User).filter_by(email=email).delete()
    db.commit()
    db.close()
    res = client.get("/categories/", headers=headers)
    assert res.status_code == 401
    assert "User not found" in res.text
def test_invalid_token_category(client):
    # Invalid token
    headers = {"Authorization": "Bearer invalidtoken"}
    res = client.get("/categories/", headers=headers)
    assert res.status_code == 401
    assert "Invalid token" in res.text

def test_category_not_found_permission(client):
    headers = register_and_login(client)
    # Update/delete non-existent category
    res = client.put("/categories/9999", json={"name": "X", "type": "expense"}, headers=headers)
    assert res.status_code == 404
    res = client.delete("/categories/9999", headers=headers)
    assert res.status_code == 404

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
    import importlib
    import sys
    modules_to_reload = [
        'app.db.models',
        'app.db.session',
        'app.schemas.user',
        'app.api.user',
        'app.api.category',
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
    if hasattr(dbsession, 'engine'):
        dbsession.engine.dispose()
    if db_path.exists():
        db_path.unlink()

USER_EMAIL = "catuser@example.com"
USER_PASS = "Test1234!"

CATEGORY_NAME = "Ăn uống"
CATEGORY_TYPE = "expense"

def register_and_login(client):
    res = client.post("/users/register", json={"email": USER_EMAIL, "password": USER_PASS})
    assert res.status_code == 200
    res = client.post("/users/login", json={"email": USER_EMAIL, "password": USER_PASS})
    assert res.status_code == 200
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_create_category(client):
    headers = register_and_login(client)
    res = client.post("/categories/", json={"name": CATEGORY_NAME, "type": CATEGORY_TYPE}, headers=headers)
    assert res.status_code == 200, res.text
    data = res.json()
    assert data["name"] == CATEGORY_NAME
    assert data["type"] == CATEGORY_TYPE

def test_get_categories(client):
    headers = register_and_login(client)
    # Tạo 2 category
    client.post("/categories/", json={"name": "Ăn uống", "type": "expense"}, headers=headers)
    client.post("/categories/", json={"name": "Lương", "type": "income"}, headers=headers)
    res = client.get("/categories/", headers=headers)
    assert res.status_code == 200
    cats = res.json()
    assert len(cats) == 2
    names = [c["name"] for c in cats]
    assert "Ăn uống" in names and "Lương" in names

def test_update_category(client):
    headers = register_and_login(client)
    res = client.post("/categories/", json={"name": "Ăn uống", "type": "expense"}, headers=headers)
    cat_id = res.json()["id"]
    res = client.put(f"/categories/{cat_id}", json={"name": "Ăn vặt", "type": "expense"}, headers=headers)
    assert res.status_code == 200
    assert res.json()["name"] == "Ăn vặt"

def test_delete_category(client):
    headers = register_and_login(client)
    res = client.post("/categories/", json={"name": "Ăn uống", "type": "expense"}, headers=headers)
    cat_id = res.json()["id"]
    res = client.delete(f"/categories/{cat_id}", headers=headers)
    assert res.status_code == 200
    # Đảm bảo đã xóa
    res = client.get("/categories/", headers=headers)
    assert all(c["id"] != cat_id for c in res.json())

def test_category_permission(client):
    # User 1 tạo category
    headers1 = register_and_login(client)
    res = client.post("/categories/", json={"name": "Ăn uống", "type": "expense"}, headers=headers1)
    cat_id = res.json()["id"]
    # User 2 không được sửa/xóa category của user 1
    res = client.post("/users/register", json={"email": "other@example.com", "password": "Test1234!"})
    res = client.post("/users/login", json={"email": "other@example.com", "password": "Test1234!"})
    token2 = res.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    res = client.put(f"/categories/{cat_id}", json={"name": "Hack", "type": "expense"}, headers=headers2)
    assert res.status_code == 403
    res = client.delete(f"/categories/{cat_id}", headers=headers2)
    assert res.status_code == 403

def test_category_validation(client):
    headers = register_and_login(client)
    # Tên rỗng
    res = client.post("/categories/", json={"name": "", "type": "expense"}, headers=headers)
    assert res.status_code == 422
    # Type sai
    res = client.post("/categories/", json={"name": "Ăn uống", "type": "other"}, headers=headers)
    assert res.status_code == 422

def test_update_category_not_found_isolated(client):
    headers = register_and_login(client)
    # Try to update a category that never existed (ID not in DB at all)
    res = client.put("/categories/123456789", json={"name": "X", "type": "expense"}, headers=headers)
    assert res.status_code == 404
    assert "not found" in res.text.lower()

def test_update_category_forbidden_isolated(client):
    headers1 = register_and_login(client)
    res = client.post("/categories/", json={"name": "Ăn uống", "type": "expense"}, headers=headers1)
    cat_id = res.json()["id"]
    # Register and login as another user
    res = client.post("/users/register", json={"email": "catforbid@example.com", "password": "Test1234!"})
    res = client.post("/users/login", json={"email": "catforbid@example.com", "password": "Test1234!"})
    token2 = res.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    res = client.put(f"/categories/{cat_id}", json={"name": "Hack", "type": "expense"}, headers=headers2)
    assert res.status_code == 403
    assert "permission denied" in res.text.lower()

def test_delete_category_not_found_isolated(client):
    headers = register_and_login(client)
    # Try to delete a category that never existed (ID not in DB at all)
    res = client.delete("/categories/123456789", headers=headers)
    assert res.status_code == 404
    assert "not found" in res.text.lower()

def test_delete_category_forbidden_isolated(client):
    headers1 = register_and_login(client)
    res = client.post("/categories/", json={"name": "Ăn uống", "type": "expense"}, headers=headers1)
    cat_id = res.json()["id"]
    # Register and login as another user
    res = client.post("/users/register", json={"email": "catdeliso@example.com", "password": "Test1234!"})
    res = client.post("/users/login", json={"email": "catdeliso@example.com", "password": "Test1234!"})
    token2 = res.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    res = client.delete(f"/categories/{cat_id}", headers=headers2)
    assert res.status_code == 403
    assert "permission denied" in res.text.lower()

def test_update_category_invalid_data(client):
    headers = register_and_login(client)
    res = client.post("/categories/", json={"name": "Ăn uống", "type": "expense"}, headers=headers)
    cat_id = res.json()["id"]
    # Empty name
    res = client.put(f"/categories/{cat_id}", json={"name": "", "type": "expense"}, headers=headers)
    assert res.status_code == 422
    # Invalid type
    res = client.put(f"/categories/{cat_id}", json={"name": "Ăn uống", "type": "other"}, headers=headers)
    assert res.status_code == 422
