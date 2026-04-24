import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base



def get_engine_and_session():
    IS_TEST = os.environ.get("APP_ENV") == "test"
    if IS_TEST and os.environ.get("TEST_DB_PATH"):
        DATABASE_URL = f"sqlite:///{os.environ['TEST_DB_PATH']}"
    elif IS_TEST:
        DATABASE_URL = "sqlite:///./test_app.db"
    else:
        DATABASE_URL = "sqlite:///./app.db"
    engine = create_engine(
        DATABASE_URL, connect_args={"check_same_thread": False}
    )
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return engine, SessionLocal

# Mặc định cho app chạy thật
engine, SessionLocal = get_engine_and_session()

def init_db():
    global engine, SessionLocal
    engine, SessionLocal = get_engine_and_session()
    Base.metadata.create_all(bind=engine)

# Dependency for FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
