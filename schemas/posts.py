from pydantic import BaseModel
from typing import Optional


class PostCreate(BaseModel):
    title: str
    content: str

class PostOut(BaseModel):
    id: int
    title: str
    content: str
    approved: bool

    owner_id: int

    class Config:
        from_attributes = True