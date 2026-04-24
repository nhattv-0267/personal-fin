def test_dashboard_summary_exception(client, monkeypatch):
    # Patch parse_month_str to raise exception to cover except branch
    headers = register_and_login(client)
    import app.api.dashboard as dashboard_mod
    monkeypatch.setattr(dashboard_mod, "parse_month_str", lambda month: (_ for _ in ()).throw(ValueError("fail")))
    res = client.get("/dashboard/summary?month=2026-04", headers=headers)
    assert res.status_code == 400
    assert "Invalid month format" in res.text
def test_dashboard_invalid_month(client):
    headers = register_and_login(client)
    res = client.get("/dashboard/summary?month=not-a-month", headers=headers)
    assert res.status_code == 400
    assert "Invalid month format" in res.text
import pytest
from httpx import AsyncClient
from datetime import date

import os
import sys
import pathlib
import uuid
import tempfile

import importlib

import pytest

# Tạo test DB isolation giống các test khác
def setup_module(module):
    db_name = f"test_app_{os.getpid()}_{uuid.uuid4().hex}.db"
    db_path = pathlib.Path(tempfile.gettempdir()) / db_name
    os.environ["TEST_DB_PATH"] = str(db_path)
    if db_path.exists():
        db_path.unlink()
    modules_to_reload = [
        'app.db.models',
        'app.db.session',
        'app.schemas.user',
        'app.schemas.category',
        'app.schemas.transaction',
        'app.api.user',
        'app.api.category',
        'app.api.transaction',
        'app.api.dashboard',
        'app.main',
    ]
    for mod in modules_to_reload:
        if mod in sys.modules:
            importlib.reload(sys.modules[mod])
        else:
            importlib.import_module(mod)

def teardown_module(module):
    db_path = os.environ.get("TEST_DB_PATH")
    if db_path and pathlib.Path(db_path).exists():
        pathlib.Path(db_path).unlink()

@pytest.fixture()
def client():
    from app.main import app
    from app.db.session import init_db
    from fastapi.testclient import TestClient
    init_db()
    return TestClient(app)

def register_and_login(client):
    email = f"user_dashboard_{uuid.uuid4().hex[:8]}@test.com"
    password = "Test1234!"
    res = client.post("/users/register", json={"email": email, "password": password})
    assert res.status_code == 200
    res = client.post("/users/login", json={"email": email, "password": password})
    assert res.status_code == 200
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def create_category(client, headers, name="Lương", type_="income"):
    res = client.post("/categories/", json={"name": name, "type": type_}, headers=headers)
    assert res.status_code == 200
    return res.json()["id"]

def create_transaction(client, headers, category_id, amount, type_, date_, desc):
    res = client.post("/transactions/", json={
        "amount": amount,
        "type": type_,
        "date": date_,
        "description": desc,
        "category_id": category_id
    }, headers=headers)
    assert res.status_code == 200
    return res.json()

def test_dashboard_summary(client):
    headers = register_and_login(client)
    cat_income = create_category(client, headers, name="Lương", type_="income")
    cat_expense = create_category(client, headers, name="Ăn uống", type_="expense")
    # Tạo các transaction
    create_transaction(client, headers, cat_income, 1000000, "income", "2026-04-01", "Lương tháng 4")
    create_transaction(client, headers, cat_income, 500000, "income", "2026-04-10", "Thưởng")
    create_transaction(client, headers, cat_expense, 200000, "expense", "2026-04-05", "Ăn sáng")
    create_transaction(client, headers, cat_expense, 300000, "expense", "2026-04-15", "Ăn trưa")
    # Gọi API dashboard
    res = client.get("/dashboard/summary?month=2026-04", headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert data["total_income"] == 1500000
    assert data["total_expense"] == 500000
    assert data["net_balance"] == 1000000
    assert data["by_category"]["income"]["Lương"] == 1500000
    assert data["by_category"]["expense"]["Ăn uống"] == 500000

def test_dashboard_summary_december(client):
    headers = register_and_login(client)
    cat_income = create_category(client, headers, name="Lương", type_="income")
    # Tạo transaction tháng 12
    create_transaction(client, headers, cat_income, 2000000, "income", "2026-12-10", "Lương tháng 12")
    # Gọi API dashboard cho tháng 12
    res = client.get("/dashboard/summary?month=2026-12", headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert data["total_income"] == 2000000
    assert data["total_expense"] == 0
    assert data["net_balance"] == 2000000
    assert data["by_category"]["income"]["Lương"] == 2000000

def test_dashboard_permission(client):
    # User 1 tạo dữ liệu
    headers1 = register_and_login(client)
    cat_income = create_category(client, headers1, name="Lương", type_="income")
    create_transaction(client, headers1, cat_income, 1000000, "income", "2026-04-01", "Lương tháng 4")
    # User 2 không thấy dữ liệu user 1
    headers2 = register_and_login(client)
    res = client.get("/dashboard/summary?month=2026-04", headers=headers2)
    assert res.status_code == 200
    data = res.json()
    assert data["total_income"] == 0
    assert data["total_expense"] == 0
    assert data["net_balance"] == 0
    assert data["by_category"] == {"income": {}, "expense": {}}
