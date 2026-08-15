from sqlalchemy import create_engine
from fastapi import Depends
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from typing import Annotated
from .config import setting

engine = create_engine(setting.DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit = False, bind=engine)

Base = declarative_base()
def create_all():
    Base.metadata.create_all(bind = engine)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
database = Annotated[Session, Depends(get_db)]