from models import UserModel
from sqlalchemy.orm import Session
from schemas import UserRegister
from collections.abc import Callable
from core import get_password_hash, verify_password, get_token_access
from datetime import datetime, timezone
from typing import Any
check_username_is_duplicate:Callable[[Session, str], UserModel | None] = lambda the_data, user_name: the_data.query(UserModel).filter(UserModel.username == user_name).first()
def register(db: Session, user_in: UserRegister):
    check_user  = check_username_is_duplicate(db, user_in.username)
    if check_user:
        return "DUPLICATE USERNAME"
    hash_pasword = get_password_hash(user_in.password)
    
    new_data = UserModel(
        username= user_in.username,
        hash_password= hash_pasword
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data

def login(email: str, password:str, db: Session):
    find_user = check_username_is_duplicate(db, email)
    if not find_user:
        return None 
    if not verify_password(password, find_user.hash_password):
        return "WRONG PASSWORD SON"
    payload:dict[str, Any] = {
        "sub": str(find_user.id),
        "role": find_user.role,
        "iat": datetime.now(timezone.utc)
    }
    the_token = get_token_access(data_pad=payload)
    return the_token