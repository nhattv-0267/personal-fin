def test_get_transaction_forbidden_vs_notfound(client):
    headers = register_and_login(client)
    # Create a transaction, then delete it to test 404
    category_id = create_category(client, headers)
    payload = {
        "amount": 1000,
        "type": "income",
        "date": "2026-04-23",
        "description": "Test",
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    tid = res.json()["id"]
    # Delete transaction directly
    import importlib as _importlib
    dbsession = _importlib.import_module('app.db.session')
    models = _importlib.import_module('app.db.models')
    db = dbsession.SessionLocal()
    db.query(models.Transaction).filter_by(id=tid).delete()
    db.commit()
    db.close()
    res = client.get(f"/transactions/{tid}", headers=headers)
    assert res.status_code == 404

    # Now create a transaction as user1, try to access as user2 (should be 403)
    res = client.post("/transactions/", json=payload, headers=headers)
    tid = res.json()["id"]
    res = client.post("/users/register", json={"email": "forbid2@example.com", "password": "Test1234!"})
    res = client.post("/users/login", json={"email": "forbid2@example.com", "password": "Test1234!"})
    token2 = res.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    res = client.get(f"/transactions/{tid}", headers=headers2)
    assert res.status_code == 403
def test_create_transaction_invalid_category(client):
    headers = register_and_login(client)
    payload = {
        "amount": 1000,
        "type": "income",
        "date": "2026-04-23",
        "description": "Test",
        "category_id": 9999
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    assert res.status_code == 400
    assert "Invalid category" in res.text


def test_create_transaction_invalid_date(client):
    headers = register_and_login(client)
    category_id = create_category(client, headers)
    payload = {
        "amount": 1000,
        "type": "income",
        "date": "not-a-date",
        "description": "Test",
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    assert res.status_code == 422
    # Pydantic/FastAPI default error message for invalid date
    assert "Input should be a valid date" in res.text or "invalid character in year" in res.text

def test_create_transaction_invalid_date_force_except(client, monkeypatch):
    headers = register_and_login(client)
    category_id = create_category(client, headers)
    import app.api.transaction as transaction_mod
    # Patch parse_date_str để raise Exception bất kỳ
    monkeypatch.setattr(transaction_mod, "parse_date_str", lambda x: (_ for _ in ()).throw(ValueError("fail")))
    payload = {
        "amount": 1000,
        "type": "income",
        "date": "2026-04-23",
        "description": "Test",
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    assert res.status_code == 422
    assert "Invalid date format" in res.text


def test_update_transaction_invalid_date(client):
    headers = register_and_login(client)
    category_id = create_category(client, headers)
    payload = {
        "amount": 1000,
        "type": "income",
        "date": "2026-04-23",
        "description": "Test",
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    tid = res.json()["id"]
    res = client.put(f"/transactions/{tid}", json={"date": "not-a-date"}, headers=headers)
    assert res.status_code == 422
    # Accept both possible error messages
    assert "Input should be None" in res.text or "Input should be a valid date" in res.text or "invalid character in year" in res.text

def test_update_transaction_invalid_date_force_except(client, monkeypatch):
    headers = register_and_login(client)
    category_id = create_category(client, headers)
    payload = {
        "amount": 1000,
        "type": "income",
        "date": "2026-04-23",
        "description": "Test",
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    tid = res.json()["id"]
    import app.api.transaction as transaction_mod
    monkeypatch.setattr(transaction_mod, "parse_date_str", lambda x: (_ for _ in ()).throw(ValueError("fail")))
    res = client.put(f"/transactions/{tid}", json={"date": "2026-04-23"}, headers=headers)
    assert res.status_code == 422

def test_get_transaction_not_found(client):
    headers = register_and_login(client)
    res = client.get("/transactions/9999", headers=headers)
    assert res.status_code == 404

def test_delete_transaction_not_found(client):
    headers = register_and_login(client)
    res = client.delete("/transactions/9999", headers=headers)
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

USER_EMAIL = "transuser@example.com"
USER_PASS = "Test1234!"
CATEGORY_NAME = "Lương"
CATEGORY_TYPE = "income"

TRANSACTION_AMOUNT = 1000000.0
TRANSACTION_TYPE = "income"
TRANSACTION_DATE = "2026-04-23"
TRANSACTION_DESC = "Lương tháng 4"

def register_and_login(client):
    res = client.post("/users/register", json={"email": USER_EMAIL, "password": USER_PASS})
    assert res.status_code == 200
    res = client.post("/users/login", json={"email": USER_EMAIL, "password": USER_PASS})
    assert res.status_code == 200
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def create_category(client, headers):
    res = client.post("/categories/", json={"name": CATEGORY_NAME, "type": CATEGORY_TYPE}, headers=headers)
    assert res.status_code == 200, res.text
    return res.json()["id"]

def test_create_transaction(client):
    headers = register_and_login(client)
    category_id = create_category(client, headers)
    payload = {
        "amount": TRANSACTION_AMOUNT,
        "type": TRANSACTION_TYPE,
        "date": TRANSACTION_DATE,
        "description": TRANSACTION_DESC,
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    assert res.status_code == 200, res.text
    data = res.json()
    assert data["amount"] == TRANSACTION_AMOUNT
    assert data["type"] == TRANSACTION_TYPE
    assert data["date"] == TRANSACTION_DATE
    assert data["description"] == TRANSACTION_DESC
    assert data["category_id"] == category_id

def test_get_transactions(client):
    headers = register_and_login(client)
    category_id = create_category(client, headers)
    payload = {
        "amount": TRANSACTION_AMOUNT,
        "type": TRANSACTION_TYPE,
        "date": TRANSACTION_DATE,
        "description": TRANSACTION_DESC,
        "category_id": category_id
    }
    client.post("/transactions/", json=payload, headers=headers)
    res = client.get("/transactions/", headers=headers)
    assert res.status_code == 200, res.text
    data = res.json()
    assert isinstance(data, list)
    assert any(tr["description"] == TRANSACTION_DESC for tr in data)

def test_get_transaction_detail(client):
    headers = register_and_login(client)
    category_id = create_category(client, headers)
    payload = {
        "amount": TRANSACTION_AMOUNT,
        "type": TRANSACTION_TYPE,
        "date": TRANSACTION_DATE,
        "description": TRANSACTION_DESC,
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    assert res.status_code == 200
    tid = res.json()["id"]
    res = client.get(f"/transactions/{tid}", headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert data["id"] == tid
    assert data["amount"] == TRANSACTION_AMOUNT

def test_update_transaction(client):
    headers = register_and_login(client)
    category_id = create_category(client, headers)
    payload = {
        "amount": TRANSACTION_AMOUNT,
        "type": TRANSACTION_TYPE,
        "date": TRANSACTION_DATE,
        "description": TRANSACTION_DESC,
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    tid = res.json()["id"]
    update_payload = {"amount": 2000000.0, "description": "Lương tháng 4 update"}
    res = client.put(f"/transactions/{tid}", json=update_payload, headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert data["amount"] == 2000000.0
    assert data["description"] == "Lương tháng 4 update"

def test_delete_transaction(client):
    headers = register_and_login(client)
    category_id = create_category(client, headers)
    payload = {
        "amount": TRANSACTION_AMOUNT,
        "type": TRANSACTION_TYPE,
        "date": TRANSACTION_DATE,
        "description": TRANSACTION_DESC,
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers)
    tid = res.json()["id"]
    res = client.delete(f"/transactions/{tid}", headers=headers)
    assert res.status_code == 200
    res = client.get(f"/transactions/{tid}", headers=headers)
    assert res.status_code == 404

def test_transaction_permission(client):
    # User 1 tạo transaction
    headers1 = register_and_login(client)
    category_id = create_category(client, headers1)
    payload = {
        "amount": TRANSACTION_AMOUNT,
        "type": TRANSACTION_TYPE,
        "date": TRANSACTION_DATE,
        "description": TRANSACTION_DESC,
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers1)
    tid = res.json()["id"]
    # User 2 không được phép truy cập
    USER2 = "otheruser@example.com"
    PASS2 = "Test1234!"
    res = client.post("/users/register", json={"email": USER2, "password": PASS2})
    res = client.post("/users/login", json={"email": USER2, "password": PASS2})
    token2 = res.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    res = client.get(f"/transactions/{tid}", headers=headers2)
    assert res.status_code == 403
    res = client.put(f"/transactions/{tid}", json={"amount": 1}, headers=headers2)
    assert res.status_code == 403
    res = client.delete(f"/transactions/{tid}", headers=headers2)
    assert res.status_code == 403

def test_update_transaction_not_found(client):
    headers = register_and_login(client)
    res = client.put("/transactions/9999", json={"amount": 123}, headers=headers)
    assert res.status_code == 404


def test_update_transaction_forbidden(client):
    headers1 = register_and_login(client)
    category_id = create_category(client, headers1)
    payload = {
        "amount": TRANSACTION_AMOUNT,
        "type": TRANSACTION_TYPE,
        "date": TRANSACTION_DATE,
        "description": TRANSACTION_DESC,
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers1)
    tid = res.json()["id"]
    # Register and login as another user
    USER2 = "updateforbid@example.com"
    PASS2 = "Test1234!"
    res = client.post("/users/register", json={"email": USER2, "password": PASS2})
    res = client.post("/users/login", json={"email": USER2, "password": PASS2})
    token2 = res.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    res = client.put(f"/transactions/{tid}", json={"amount": 1}, headers=headers2)
    assert res.status_code == 403

def test_update_transaction_not_found_isolated(client):
    headers = register_and_login(client)
    # Try to update a transaction that never existed (ID not in DB at all)
    res = client.put("/transactions/123456789", json={"amount": 123}, headers=headers)
    assert res.status_code == 404
    assert "Not found" in res.text or "not found" in res.text


def test_update_transaction_forbidden_isolated(client):
    headers1 = register_and_login(client)
    category_id = create_category(client, headers1)
    payload = {
        "amount": TRANSACTION_AMOUNT,
        "type": TRANSACTION_TYPE,
        "date": TRANSACTION_DATE,
        "description": TRANSACTION_DESC,
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers1)
    tid = res.json()["id"]
    # Register and login as another user
    USER2 = "forbidiso@example.com"
    PASS2 = "Test1234!"
    res = client.post("/users/register", json={"email": USER2, "password": PASS2})
    res = client.post("/users/login", json={"email": USER2, "password": PASS2})
    token2 = res.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    # Try to update as user2 (should be 403)
    res = client.put(f"/transactions/{tid}", json={"amount": 1}, headers=headers2)
    assert res.status_code == 403
    assert "forbidden" in res.text or "Forbidden" in res.text

def test_delete_transaction_not_found_isolated(client):
    headers = register_and_login(client)
    # Try to delete a transaction that never existed (ID not in DB at all)
    res = client.delete("/transactions/123456789", headers=headers)
    assert res.status_code == 404
    assert "Not found" in res.text or "not found" in res.text


def test_delete_transaction_forbidden_isolated(client):
    headers1 = register_and_login(client)
    category_id = create_category(client, headers1)
    payload = {
        "amount": TRANSACTION_AMOUNT,
        "type": TRANSACTION_TYPE,
        "date": TRANSACTION_DATE,
        "description": TRANSACTION_DESC,
        "category_id": category_id
    }
    res = client.post("/transactions/", json=payload, headers=headers1)
    tid = res.json()["id"]
    # Register and login as another user
    USER2 = "deliso@example.com"
    PASS2 = "Test1234!"
    res = client.post("/users/register", json={"email": USER2, "password": PASS2})
    res = client.post("/users/login", json={"email": USER2, "password": PASS2})
    token2 = res.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}
    # Try to delete as user2 (should be 403)
    res = client.delete(f"/transactions/{tid}", headers=headers2)
    assert res.status_code == 403
    assert "forbidden" in res.text or "Forbidden" in res.text
