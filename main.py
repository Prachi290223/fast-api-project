from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app=FastAPI()

@app.get('/blog')
def index():
    return {'data':'blog list'}

@app.get('/blog/unpublished')
def unpublished():
    return {'data':"all unpublished blog"}

@app.get('/blog/{id}')
def show(id:int):
    return {'data':id}

@app.get('/blog/{id}/comments')
def comments(id):
    return {'data':{'1','2'}}

class Blog(BaseModel):
    title:str
    body:str
    published:Optional[bool]

@app.post('/blog')
def create_blog(blog:Blog):
    return {"data":f"Blog is created with title as {blog.title}"}

