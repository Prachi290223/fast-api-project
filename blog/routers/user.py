from fastapi import APIRouter, FastAPI
from .. import schema,models,hashing
from ..database import get_db                    
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,Response,status,HTTPException
from ..hashing import Hash
from ..repositary import user_repo



router = APIRouter(
    tags=['User'],
    prefix='/users'
)

@router.post('/',response_model=schema.showUser)
def create_user(request:schema.User,db:Session=Depends(get_db)):
    return user_repo.create_user(request,db)

@router.get('/{id}',response_model=schema.showUser)
def get_user(id:int,db:Session=Depends(get_db)):
    return user_repo.get_user(id,db)

        