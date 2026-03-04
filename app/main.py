from fastapi import FastAPI
from db.database import engine, Base
from routers import users, posts, comments


from models.posts import Post
from models.users import User  
from core.auth import get_current_user
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from schemas.posts import PostCreate, PostOut

Base.metadata.create_all(bind=engine)

app = FastAPI(title="BlogHub")

app.include_router(users.router)
app.include_router(posts.router)
app.include_router(comments.router)




