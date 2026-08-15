from pwdlib import PasswordHash
from datetime import datetime, timezone, timedelta
from jwt import encode, decode, ExpiredSignatureError, InvalidTokenError
from typing import Any, Optional
from copy import deepcopy
from .config import setting
password_hash = PasswordHash.recommended()

def get_password_hash(the_password: str):
    return password_hash.hash(the_password)

def verify_password(the_password_to_check: str, check_password: str):
    return password_hash.verify(the_password_to_check, check_password)

def get_token_access(data_pad: dict[str, Any], time_expire: Optional[timedelta] = None) -> str:
    to_encode = deepcopy(data_pad)
    to_encode.update(
        {
            "exp": datetime.now(timezone.utc) + (time_expire or timedelta(minutes=setting.ACCESS_TOKEN_EXPIRE_MINUTES))
        }
    )
    token = encode(to_encode, setting.SECRET_KEY, algorithm=setting.ALGORITHMS)
    return token 
def decode_token(token:str):
    try:
        pad_load = decode(
            jwt=token,
            key=setting.SECRET_KEY,
            algorithms=[setting.ALGORITHMS]
        )
        return pad_load
    except ExpiredSignatureError:
        raise Exception("Lỗi Token Hết mẹ nó hạn")
    except InvalidTokenError:
        raise Exception("Lỗi Token hợp lệ đell đâu")
