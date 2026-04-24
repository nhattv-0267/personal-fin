

import os
import pytest
import uuid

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
        'app.schemas.category',
        'app.schemas.transaction',
        'app.api.user',
        'app.api.category',
        'app.api.transaction',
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

def register_and_login(client):
    email = f"user_sec_{uuid.uuid4().hex[:8]}@test.com"
    password = "Test1234!"
    res = client.post("/users/register", json={"email": email, "password": password})
    assert res.status_code == 200
    res = client.post("/users/login", json={"email": email, "password": password})
    assert res.status_code == 200
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_protected_endpoints_require_auth(client):
    # Các endpoint cần token
    endpoints = [
        ("get", "/categories/"),
        ("post", "/categories/"),
        ("get", "/transactions/"),
        ("post", "/transactions/"),
        ("get", "/dashboard/summary?month=2026-04"),
        ("get", "/transactions/export?from=2026-04-01&to=2026-04-30"),
    ]
    for method, url in endpoints:
        res = getattr(client, method)(url)
        assert res.status_code in (401, 403), f"{url} should require auth, got {res.status_code}"

def test_user_cannot_access_others_data(client):
    # User 1 tạo dữ liệu
    headers1 = register_and_login(client)
    res = client.post("/categories/", json={"name": "Lương", "type": "income"}, headers=headers1)
    cat_id = res.json()["id"]
    res = client.post("/transactions/", json={"amount": 1000, "type": "income", "date": "2026-04-01", "description": "Test", "category_id": cat_id}, headers=headers1)
    tr_id = res.json()["id"]
    # User 2 không truy cập được
    headers2 = register_and_login(client)
    res = client.get(f"/transactions/{tr_id}", headers=headers2)
    assert res.status_code in (403, 404)
    res = client.put(f"/transactions/{tr_id}", json={"amount": 2000}, headers=headers2)
    assert res.status_code in (403, 404)
    res = client.delete(f"/transactions/{tr_id}", headers=headers2)
    assert res.status_code in (403, 404)
    # Export CSV chỉ thấy data của mình
    res = client.get("/transactions/export?from=2026-04-01&to=2026-04-30", headers=headers2)
    assert "Test" not in res.text
