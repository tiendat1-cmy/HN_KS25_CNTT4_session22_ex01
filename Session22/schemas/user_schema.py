from pydantic import BaseModel, ConfigDict, Field, EmailStr

class UserRegister(BaseModel):
    username: EmailStr = Field(..., min_length=1, examples=["siuotp@gmail.com"])
    password: str = Field(..., min_length=8, examples=["12345678"])


class UserRegisterOutput(BaseModel):
    id: int
    role: str
    username: str 
    is_activate: bool
    
    model_config = ConfigDict(
        from_attributes= True,
        str_strip_whitespace=True,
        extra="forbid"
    )

class UserLogin(BaseModel):
    username: EmailStr
    password: str = Field(..., min_length=8)
