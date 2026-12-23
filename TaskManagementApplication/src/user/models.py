from src.utils.db import Base
from sqlalchemy import Column,String, Integer, DateTime, Boolean
class UserModel(Base):
    __tablename__="usertable"
    id= Column(Integer, primary_key=True)
    name= Column(String)
    username= Column(String,nullable=False)
    hashed_password= Column(String,nullable=False)
    email= Column(String)