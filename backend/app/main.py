
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.session import init_db
from app.api import user, category, transaction, dashboard, export


app = FastAPI(title="Personal Finance Tracker API")

# CORS config: allow frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(user.router)
app.include_router(category.router)
app.include_router(export.router)
app.include_router(transaction.router)
app.include_router(dashboard.router)

@app.get("/")
def root():
    return {"message": "API is running!"}
