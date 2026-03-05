<h1 align="center">🐇 FastAPI + RabbitMQ</h1>
<p align="center">
  Template de microsserviços com FastAPI, RabbitMQ e autenticação JWT.
</p>
<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white"/>
  <img alt="RabbitMQ" src="https://img.shields.io/badge/RabbitMQ-FF6600?style=for-the-badge&logo=rabbitmq&logoColor=white"/>
  <img alt="Docker" src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
  <img alt="MySQL" src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white"/>
  <img alt="License" src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge"/>
</p>

---

## 📋 Sobre

Template prático de **arquitetura de microsserviços** combinando **FastAPI** como framework web, **RabbitMQ** para comunicação assíncrona entre serviços e **MySQL** como banco de dados. Inclui autenticação via **JWT**.

## ✨ Funcionalidades

- ⚡ API REST com FastAPI e documentação automática (Swagger)
- 🐇 Mensageria assíncrona com RabbitMQ (Pika)
- 🔒 Autenticação e autorização com JWT (python-jose)
- 🔑 Hash seguro de senhas com bcrypt (passlib)
- 🗄️ ORM com SQLAlchemy + MySQL (PyMySQL)
- 🐳 Containerizado com Docker e Docker Compose

## 🏗️ Arquitetura

```
FastAPI-RabbitMQ/
├── app/              # Código da aplicação FastAPI
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## 📦 Instalação

```bash
git clone https://github.com/LuigiNeto01/FastAPI-RabbitMQ.git
cd FastAPI-RabbitMQ

cp .env.example .env
# Configure: DATABASE_URL, SECRET_KEY, RABBITMQ_URL

docker-compose up -d
```

A API estará disponível em `http://localhost:8000` e a documentação em `http://localhost:8000/docs`.

## 🚀 Tecnologias

| Tecnologia | Uso |
|---|---|
| FastAPI | Framework web |
| RabbitMQ + Pika | Mensageria |
| SQLAlchemy | ORM |
| MySQL + PyMySQL | Banco de dados |
| python-jose | JWT |
| passlib + bcrypt | Segurança |
| Uvicorn | Servidor ASGI |
| Docker | Containerização |

## 📝 Licença

MIT © [LuigiNeto01](https://github.com/LuigiNeto01)

---

<p align="center">Feito com ❤️ por <a href="https://github.com/LuigiNeto01">LuigiNeto01</a></p>
