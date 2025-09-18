from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import DATABASE_URL

# Cria engine para conectar ao MySQL
engine = create_engine(DATABASE_URL)

# Cria SessionLocal para transações
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base usada para os modelos ORM
Base = declarative_base()
