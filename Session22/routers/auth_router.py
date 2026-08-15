from fastapi import APIRouter, status, HTTPException, Depends
from fastapi.requests import Request
from fastapi.security import OAuth2PasswordRequestForm
from core import database
from schemas import UserRegister, UserRegisterOutput, TokenResponse
from services import register, login
from response import StandarResponse

router = APIRouter(
    prefix="/Auth",
    tags=["Auth"]
)

@router.post("/register", response_model=StandarResponse[UserRegisterOutput], status_code=status.HTTP_201_CREATED)
def create_a_new_user(request: Request, user_in: UserRegister, db: database):
    check = register(db, user_in)
    if check == "DUPLICATE USERNAME":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User name bị trùng!"
        )
    return StandarResponse(
            status_code=status.HTTP_201_CREATED,
            message="Tạo thành công người dùng !",
            data=check,
            path = request.url.path,
            error=None
        )
@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def login_user(request: Request, db: database, user_login:OAuth2PasswordRequestForm = Depends()):
    check = login(user_login.username, user_login.password, db)
    if not check:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={
                    "message": "Người dùng này chưa có tài khoản !",
                    "error": "THIS MATHER PHẮC HAVE NOT ACCCOUNT !"
                }
            )
    if check == "WRONG PASSWORD SON":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Tài khoản email hoặc mật khẩu bị sai !",
                "error":"YOU MA THẺ PHẮC THIS IS THE WORNG INPUT MAN !"
            }
        )
    return {
        "access_token": check,
        "token_type": "bearer"
    }