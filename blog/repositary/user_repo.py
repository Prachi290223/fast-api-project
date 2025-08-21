from fastapi import APIRouter, FastAPI
from typing import List
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,Response,status,HTTPException
from .. import schema,models,hashing
from ..database import get_db
from .. routers import *
from ..hashing import Hash

def create_user(request,db:Session):
    new_user=models.User(name=request.name,email=request.email,password=Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_user(id,db:Session):
    user=db.query(models.User).filter(models.User.id==id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'user with id {id} is not available')
    return user

