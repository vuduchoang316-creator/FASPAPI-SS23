from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from middleware import request_middleware
from routers.auth import router as auth_router
from routers.resource_router import router as resource_router
from routers.user import router as user_router

app = FastAPI(
    title="Learning Resource API",
    description="API quản lý tài nguyên học tập có bảo mật JWT"
)


# ==========================================
# CORS
# ==========================================

allowed_origins = [
    "http://localhost:3000",
    "http://localhost:5173",
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=[
        "GET",
        "POST",
        "PATCH",
        "DELETE",
        "OPTIONS"
    ],
    allow_headers=[
        "Authorization",
        "Content-Type"
    ],
)


# ==========================================
# Custom Middleware
# ==========================================

app.middleware("http")(request_middleware)


# ==========================================
# Routers
# ==========================================

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(resource_router)


# ==========================================
# Health
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "ok"
    }