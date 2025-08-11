from pydantic_settings import BaseSettings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

class AppConfig(BaseSettings):
    # Example: postgresql+psycopg2://postgres:postgres@localhost:5432/fastapi1
    postgres_url: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/fastapi1"

config = AppConfig()

engine = create_engine(config.postgres_url, future=True, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
