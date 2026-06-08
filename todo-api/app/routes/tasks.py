from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
 
from app.database import get_db
from app import models, schemas
 
router = APIRouter()
 
 
@router.post("/", response_model=schemas.TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    """Cria uma nova tarefa."""
    new_task = models.Task(**task.model_dump())
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task
 
 
@router.get("/", response_model=List[schemas.TaskResponse])
def list_tasks(completed: bool = None, db: Session = Depends(get_db)):
    """
    Lista todas as tarefas.
    
    - **completed=true** → apenas tarefas concluídas
    - **completed=false** → apenas tarefas pendentes
    - (sem filtro) → todas as tarefas
    """
    query = db.query(models.Task)
    if completed is not None:
        query = query.filter(models.Task.completed == completed)
    return query.all()
 
 
@router.get("/{task_id}", response_model=schemas.TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Busca uma tarefa pelo ID."""
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail=f"Tarefa com id {task_id} não encontrada")
    return task
 
 
@router.put("/{task_id}", response_model=schemas.TaskResponse)
def update_task(task_id: int, data: schemas.TaskUpdate, db: Session = Depends(get_db)):
    """Atualiza uma tarefa existente."""
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail=f"Tarefa com id {task_id} não encontrada")
 
    # Atualiza apenas os campos enviados
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
 
    db.commit()
    db.refresh(task)
    return task
 
 
@router.patch("/{task_id}/complete", response_model=schemas.TaskResponse)
def complete_task(task_id: int, db: Session = Depends(get_db)):
    """Marca uma tarefa como concluída."""
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail=f"Tarefa com id {task_id} não encontrada")
    task.completed = True
    db.commit()
    db.refresh(task)
    return task
 
 
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Remove uma tarefa."""
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail=f"Tarefa com id {task_id} não encontrada")
    db.delete(task)
    db.commit()
 