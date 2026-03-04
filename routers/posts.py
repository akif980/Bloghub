from fastapi import APIRouter, Depends, HTTPException
from models.posts import Post
from schemas.posts import PostCreate, PostOut
from core.auth import get_current_user
from db.database import get_db
from sqlalchemy.orm import Session
from models.users import User
from core.auth import create_token


router = APIRouter(prefix="/posts", tags=["Posts"])

@router.post("/", response_model=PostOut)

def create_post(data: PostCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    post = Post(title=data.title, content=data.content, owner_id=user.id)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


# @router.get("/", response_model=list[PostOut])
# def list_posts(db: Session = Depends(get_db)):
#     return db.query(Post).filter(Post.approved == True).all()

@router.get("/", response_model=list[PostOut])
def list_posts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # ADMIN  see all posts
    if current_user.role == "admin":
        return db.query(Post).all()

    # USER see only approved posts
    return db.query(Post).filter(Post.approved == True).all()

@router.get("/{post_id}", response_model=PostOut)
def get_single_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(404, "Post not found")

    
    if current_user.role == "admin":
        return post


    if post.owner_id == current_user.id:
        return post

    raise HTTPException(403, "Not allowed")


    
@router.put("/{post_id}")
def update_post(post_id: int, data: PostCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post or post.owner_id != user.id:
        raise HTTPException(403, "Not allowed")
    post.title = data.title
    post.content = data.content
    db.commit()
    return {"msg": "updated"}


@router.delete("/{post_id}")
def delete_post(post_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    post = db.query(Post).filter(Post.id == post_id).first()


    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")

    if post.owner_id != user.id and user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not allowed")
    db.delete(post)
    db.commit()
    return {"msg": "deleted"}


@router.put("/approve/{post_id}")
def approve_post(post_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(403, "Admin only")
    post = db.query(Post).filter(Post.id == post_id).first()
    post.approved = True
    db.commit()
    return {"msg": "approved"}


@router.put("/reject/{post_id}")
def reject_post(post_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(403, "Admin only")
    post = db.query(Post).filter(Post.id == post_id).first()
    post.approved = False
    db.commit()
    return {"msg": "post is rejected"}



