from src.user.dtos import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from src.user.models import UserModel
from fastapi import HTTPException
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
from src.utils.settings import settings
from datetime import datetime, timedelta

passhash=PasswordHash.recommended()
def get_password_hash(password):
    return passhash.hash(password)
def verify_password(plain_password, hashed_password):
    return passhash.verify(plain_password, hashed_password)
def register_user(body: UserSchema, db: Session):
    is_user=db.query(UserModel).filter(UserModel.username==body.username).first()
    if is_user:
        raise HTTPException(400,detail="username already exists")
    is_email = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_email:
        raise HTTPException(400, detail="email already exists")
    new_user=UserModel(
        name=body.name,
        username = body.username,
        hashed_password = get_password_hash(body.password),
        email = body.email
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
def login_user(body:LoginSchema, db: Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(401, detail="username incorrect")
    if not verify_password(body.password,user.hashed_password):
        raise HTTPException(401, detail="password incorrect")

    encoded_jwt = jwt.encode({"_id":user.id,"exp":datetime.now()+timedelta(seconds=1)}, settings.SECRET_KEY, settings.ALGORITHM)
    return {
        "token": encoded_jwt
    }
def is_authenticated(req, db):
    try:
        token=req.headers.get("authorization")
        if not token:
            raise HTTPException(401, detail="user unauthorized")
        token= token.split(" ")[-1]
        user_id=jwt.decode(token, settings.SECRET_KEY,algorithms= settings.ALGORITHM).get("_id")
        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(401, detail="user unauthorized")
    except InvalidTokenError as e:
        raise HTTPException(401, detail="user unauthorized")