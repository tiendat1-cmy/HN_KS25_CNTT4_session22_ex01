from core import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, Enum
import enum
class UserRole(str, enum.Enum):
    User= "User" 
    Admin = "Admin"
    Gay = "Gay"
    Supergay = "Supergay"


class UserModel(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    role: Mapped[str] = mapped_column(Enum(UserRole), default=UserRole.User)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    hash_password: Mapped[str] = mapped_column(String(100))
    is_activate: Mapped[bool] = mapped_column(Boolean, default=True)
    