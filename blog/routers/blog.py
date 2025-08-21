from fastapi import APIRouter, FastAPI
from typing import List
from sqlalchemy.orm import Session
from fastapi import FastAPI,Depends,Response,status,HTTPException
from .. import schema,models,hashing,oauth2
from ..database import get_db
from ..repositary import blog_repo


router = APIRouter(
    tags=['Blogs'],
    prefix='/blog'
)

@router.get('/',response_model=List[schema.showBlog])
def all_blog(db:Session=Depends(get_db),current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog_repo.get_blog(db)


@router.post('/')
def create(request:schema.Blog,db:Session=Depends(get_db),current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog_repo.create(db,request)


@router.get('/{id}',status_code=200,response_model=schema.showBlog)
def show(id,response:Response,db:Session=Depends(get_db),current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog_repo.show(db,response,id)


@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def destroy(id,db:Session=Depends(get_db),current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog_repo.destroy(id,db)


@router.put('/{id}',status_code=status.HTTP_200_OK)
def update(id,request:schema.Blog,db:Session=Depends(get_db),current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog_repo.update(id,request,db)
    