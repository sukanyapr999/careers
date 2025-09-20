from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from pydantic_settings import BaseSettings
from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Load settings from .env
class Settings(BaseSettings):
    APP_NAME: str
    DATABASE_URL: str

    class Config:
        env_file = ".env"

settings = Settings()

# Database URL from .env
DATABASE_URL = settings.DATABASE_URL

# SQLAlchemy setup
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
