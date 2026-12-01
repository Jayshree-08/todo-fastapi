from pydantic import BaseModel

class Task(BaseModel):
    title: str
    completed: bool = False

class TaskResponse(BaseModel):
    id: int
    title: str
    completed: bool

class MessageResponse(BaseModel):
    message: str