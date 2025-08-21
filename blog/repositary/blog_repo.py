from fastapi import APIRouter, FastAPI
from typing import List
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,Response,status,HTTPException
from .. import schema,models,hashing
from ..database import get_db
from .. routers import *

def get_blog(db:Session):
    blogs=db.query(models.Blog).all()
    return blogs

def create(db:Session,request):
    new_blog=models.Blog(title=request.title,body=request.body,user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def show(db:Session,request,id):
    blog=db.query(models.Blog).filter(models.Blog.id==id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'blog with id {id} is not available')
    return blog

def destroy(id,db:Session):
    
    db.query(models.Blog).filter(models.Blog.id==id).delete(synchronize_session=False)
    db.commit()
    return 'deleted'

def update(id,request:schema.Blog,db:Session):
    print(id)
    blog=db.query(models.Blog).filter(models.Blog.id==id)
    print(blog)
    if not blog.first(): 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'blog with id {id} is not available')

    
    blog.update(request.dict())
    # blog.update({"title":request.title,'body':request.body})
    db.commit()
    # db.refresh(blog.first())
    return "updated"

