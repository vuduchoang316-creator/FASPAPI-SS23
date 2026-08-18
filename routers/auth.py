from fastapi import APIRouter, HTTPException, status

from data import users
from schemas import LoginRequest, LoginResponse
from auth import create_access_token


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/login",
    response_model=LoginResponse
)
def login(data: LoginRequest):

    # 1. Tìm username
    user = users.get(data.username)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username không tồn tại"
        )

    # 2. Kiểm tra password
    if data.password != user["password"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sai mật khẩu"
        )

    # 3. Kiểm tra tài khoản bị khóa
    if user["is_active"] is False:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tài khoản đã bị khóa"
        )

    # 4. Tạo JWT
    access_token = create_access_token(
        username=user["username"],
        role=user["role"]
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }