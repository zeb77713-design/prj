from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import create_db_and_tables
from routers.user import auth_router, user_router   # import the 2 routers
from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield
    print("shutdown")

app = FastAPI(lifespan=lifespan)

# register both routers
app.include_router(auth_router)
app.include_router(user_router)

# vue origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",   # Vite default
        "http://localhost:8080",   # Vue CLI default
        "http://127.0.0.1:5173",
        "http://127.0.0.1:8080",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




@app.get("/")
async def root():
    return {"message": "Welcome to my API 🚀"}
