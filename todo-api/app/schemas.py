from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
 
 
class TaskCreate(BaseModel):
    """Dados necessários para criar uma tarefa."""
    title: str = Field(..., min_length=1, max_length=100, example="Estudar FastAPI")
    description: Optional[str] = Field(None, max_length=500, example="Ver a documentação oficial")
 
 
class TaskUpdate(BaseModel):
    """Dados para atualizar uma tarefa (todos opcionais)."""
    title: Optional[str] = Field(None, min_length=1, max_length=100, example="Estudar FastAPI")
    description: Optional[str] = Field(None, max_length=500, example="Ver a documentação oficial")
    completed: Optional[bool] = Field(None, example=True)
 
 
class TaskResponse(BaseModel):
    """Dados retornados pela API."""
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: Optional[datetime]
 
    class Config:
        from_attributes = True  # Permite converter objeto SQLAlchemy em JSON
 