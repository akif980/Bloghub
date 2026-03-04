# from models import Comment, Post, User
from schemas.comments import CommentOut,CommentCreate
from core.auth import get_current_user
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from fastapi import APIRouter, Depends, HTTPException,status
from models.comments import Comment
from models.posts import Post
from models.users import User

router = APIRouter(prefix="/comments", tags=["Comments"])

@router.post("/", response_model=CommentOut)
def create_comment(data: CommentCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    comment = Comment(text=data.text, owner_id=user.id, post_id=data.post_id)
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment

@router.put("/{comment_id}")
def update_comment(comment_id: int, data: CommentCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not comment or comment.owner_id != user.id:
        raise HTTPException(403, "Not allowed")
    comment.text = data.text
    db.commit()
    return {"msg": "updated"}

@router.delete("/{comment_id}")
def delete_comment(comment_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    # if not comment or comment.owner_id != user.id:
    
    if user.role != "admin" and comment.owner_id != user.id:    
        raise HTTPException(403, "Not allowed")
    db.delete(comment)
    db.commit()
    return {"msg": "deleted"}


@router.get("/", response_model=list[CommentOut])

def list_comments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # ADMIN  see all comments
    if current_user.role == "admin":
        return db.query(Comment).all()

       # USER see comments of approved posts
    return (
        db.query(Comment).filter(Post.status == "approved").all()
    )








