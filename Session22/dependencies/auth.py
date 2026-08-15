from fastapi import status, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
# from fastapi.requests import Request
from core import get_db
from models import UserModel
from core import decode_token
import jwt
register_form = OAuth2PasswordBearer(
    tokenUrl="/Auth/login"
)

def get_current_user(db:Session = Depends(get_db), token: str = Depends(register_form)) -> UserModel:
    credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        payload = decode_token(token)
        user_id = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token hết hạn"
        )
    except jwt.PyJWTError:
        raise credentials_exception
    
    user_to_find = db.query(UserModel).filter(UserModel.id == int(user_id)).first()
    if user_to_find is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lỗi Người dùng làm đell gì tồn tại"
        )
    if not user_to_find.is_activate:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Lỗi Người dùng BỊ BAN"
        )
    return user_to_find

def check_role(access_role: list[str]):
    def check(CurrentUser: UserModel = Depends(get_current_user)) -> UserModel | Exception:
        if not CurrentUser.role in access_role:
            return HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Bạn không đủ quyền để làm này !"
            )
        return CurrentUser
    return check

