from pydantic import BaseModel
from typing import Optional

class Task(BaseModel):
    id: Optional[int] = None  
    title: str
    description: Optional[str] = None
    completed: bool = False
 
class User(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
