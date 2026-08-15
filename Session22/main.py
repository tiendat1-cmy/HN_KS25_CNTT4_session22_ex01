from fastapi import FastAPI
from exception import global_error, validate_error, http_error
from models import *
from core import create_all
from routers import AuRouter, UsRouter
app = FastAPI()
global_error(app)
validate_error(app)
http_error(app)

create_all()
app.include_router(AuRouter)
app.include_router(UsRouter)
@app.get("/")
def home():
    return {
        "message": "API đang chạy ;-;"
    }
