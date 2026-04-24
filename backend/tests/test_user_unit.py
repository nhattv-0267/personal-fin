import pytest
from app.api import user as user_mod
from jose import jwt
from datetime import timedelta

SECRET_KEY = user_mod.SECRET_KEY
ALGORITHM = user_mod.ALGORITHM

def test_get_password_hash_and_verify():
    password = "Test1234!"
    hashed = user_mod.get_password_hash(password)
    assert hashed != password
    assert user_mod.verify_password(password, hashed)
    assert not user_mod.verify_password("wrong", hashed)

def test_create_access_token_and_decode():
    data = {"sub": "123", "email": "a@b.com"}
    token = user_mod.create_access_token(data)
    decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    assert decoded["sub"] == "123"
    assert decoded["email"] == "a@b.com"
    # Test with expires_delta
    token2 = user_mod.create_access_token(data, expires_delta=timedelta(minutes=1))
    decoded2 = jwt.decode(token2, SECRET_KEY, algorithms=[ALGORITHM])
    assert decoded2["sub"] == "123"

def test_get_current_user_invalid_token(monkeypatch):
    # Token không hợp lệ
    class DummyDB: pass
    with pytest.raises(user_mod.HTTPException) as exc:
        user_mod.get_current_user(token="invalid", db=DummyDB())
    assert exc.value.status_code == 401

def test_get_current_user_user_not_found(monkeypatch):
    # Token hợp lệ nhưng user_id không có trong DB
    class DummyDB:
        def query(self, model):
            class Q:
                def filter(self, *a, **k):
                    class F:
                        def first(self):
                            return None
                    return F()
            return Q()
    token = user_mod.create_access_token({"sub": "9999"})
    with pytest.raises(user_mod.HTTPException) as exc:
        user_mod.get_current_user(token=token, db=DummyDB())
    assert exc.value.status_code == 401
