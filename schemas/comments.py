from pydantic import BaseModel
from typing import Optional

class CommentCreate(BaseModel):
    text: str
    post_id: int

class CommentOut(BaseModel):
    id: int
    text: str
    owner_id: int
    post_id: int

    class Config:
     from_attributes = True