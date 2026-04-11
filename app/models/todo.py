from pydantic import BaseModel, Field
from typing import Optional


class CreateTodo(BaseModel):
    content: str = Field(..., max_length=100, min_length=3)
    is_completed: bool = False