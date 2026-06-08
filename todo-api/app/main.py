from fastapi import FastAPI
from app.database import Base, engine
from app.routes import tasks
 
# Cria as tabelas no banco de dados
Base.metadata.create_all(bind=engine)
 
app = FastAPI(
    title="📝 Todo List API",
    description="API de Lista de Tarefas feita com FastAPI + SQLite",
    version="1.0.0"
)
 
# Registra as rotas
app.include_router(tasks.router, prefix="/tasks", tags=["Tarefas"])
 
 
@app.get("/", tags=["Status"])
def root():
    return {"status": "online", "message": "Bem-vindo à Todo List API! Acesse /docs para ver a documentação."}