project/
│── app/
│   ├── main.py            # FastAPI - entrada principal
│   ├── auth.py            # Rotas de login e registro
│   ├── models.py          # Modelos (User, etc.)
│   ├── schemas.py         # Pydantic (validação)
│   ├── db.py              # Banco simples (SQLite)
│   ├── rabbit.py          # Conexão RabbitMQ (producer e consumer base)
│   └── tasks.py           # Workers (processamento pesado)
│
├── docker-compose.yml     # Subir RabbitMQ facilmente
├── requirements.txt
