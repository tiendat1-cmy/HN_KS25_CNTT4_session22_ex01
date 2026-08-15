from fastapi import APIRouter, status, Depends
from fastapi.requests import Request
# from fastapi.security import OAuth2PasswordRequestForm
from core import database
from schemas import  UserRegisterOutput
# from services import register, login
from response import StandarResponse
from models import UserModel
from dependencies import get_current_user

router = APIRouter(
    prefix="/api",
    tags=["API"]
)

@router.get("/profile", response_model=StandarResponse[str], status_code=status.HTTP_200_OK)
def get_profile(request: Request, current_user: UserModel = Depends(get_current_user)):
    return StandarResponse(
        status_code=status.HTTP_200_OK,
        message="Kiểm tra thành công !",
        error=None,
        path=request.url.path,
        data=f"Wellcome {str(current_user.username)[:5:]} !"
    )