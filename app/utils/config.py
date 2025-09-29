"""Carregamento de variáveis de ambiente (.env)."""
from pydantic import BaseSettings, PostgresDsn

class Settings(BaseSettings):
    DATABASE_URL: PostgresDsn
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    DEBUG: bool = True
    DEFAULT_INITIAL_CASH: float = 100000
    DEFAULT_COMMISSION: float = 0.001
    DEFAULT_TIMEFRAME: str = "1d"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
