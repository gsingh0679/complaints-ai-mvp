import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Clearview Bank - Complaints Management AI"
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", 
        "postgresql://postgres:postgres@localhost:5432/complaints_db"
    )
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    VULNERABLE_AGE_THRESHOLD: int = 70
    HIGH_VALUE_THRESHOLD: float = 1000.00
    AUTO_CONFIDENCE_THRESHOLD: float = 80.00

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()
