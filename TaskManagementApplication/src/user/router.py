from fastapi import APIRouter, Depends, status, Request
from sqlalchemy.orm import Session
from src.user import controller
from src.utils.db import get_db
from src.user.dtos import UserSchema, UserResponseSchema, LoginSchema
user_routes= APIRouter(prefix="/user")

@user_routes.post("/register",response_model=UserResponseSchema,status_code=status.HTTP_201_CREATED)
def register_user(body: UserSchema,db: Session=Depends(get_db)):
    return controller.register_user(body,db)
@user_routes.post("/login")
def login_user(body: LoginSchema,db: Session=Depends(get_db)):
    return controller.login_user(body,db)

@user_routes.get("/is_auth")
def is_auth(req: Request, db: Session=Depends(get_db)):
    return controller.is_authenticated(req, db)



