📝 Todo List API
API REST de lista de tarefas construída com FastAPI + SQLite.
🚀 Tecnologias

FastAPI 
SQLAlchemy
SQLite 
Pydantic

⚙️ Como rodar localmente
1. Clone o repositório
bashgit clone https://github.com/seu-usuario/todo-api.git
cd todo-api
2. Crie um ambiente virtual
bashpython -m venv venv

# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate
3. Instale as dependências
bashpip install -r requirements.txt
4. Rode o servidor
bashuvicorn app.main:app --reload
5. Acesse a documentação
Abra no navegador: http://localhost:8000/docs

📌 Endpoints
MétodoRotaDescrição
GET/tasks Lista todas as tarefas
GET/tasks?completed=true Filtra por status
GET/tasks/{id} Busca uma tarefa
POST/tasks Cria uma tarefa
PUT/tasks/{id} Atualiza uma tarefa
PATCH/tasks/{id}/complete Marca como concluída
DELETE/tasks/{id} Remove uma tarefa

📂 Estrutura do projeto
todo-api/
├── app/
│   ├── main.py        # Ponto de entrada da aplicação
│   ├── database.py    # Configuração do banco de dados
│   ├── models.py      # Tabelas do banco (SQLAlchemy)
│   ├── schemas.py     # Validação de dados (Pydantic)
│   └── routes/
│       └── tasks.py   # Rotas da API
├── requirements.txt
└── README.md
