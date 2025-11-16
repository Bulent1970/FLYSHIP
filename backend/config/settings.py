"""
Application Settings and Configuration
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings"""

    # Application
    APP_NAME: str = "B2B Market Intelligence Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # API Keys
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None

    # Database
    DATABASE_URL: str = "postgresql://localhost/flyship"
    REDIS_URL: str = "redis://localhost:6379"
    MONGODB_URL: str = "mongodb://localhost:27017"

    # CORS
    ALLOWED_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
    ]

    # API Settings
    API_V1_PREFIX: str = "/api/v1"

    # Data Sources
    UN_COMTRADE_API_KEY: Optional[str] = None
    WORLD_BANK_API_URL: str = "https://api.worldbank.org/v2"
    ITC_TRADEMAP_API_KEY: Optional[str] = None

    # Cache Settings
    CACHE_TTL: int = 3600  # 1 hour
    ENABLE_CACHE: bool = True

    # LLM Settings
    DEFAULT_LLM_MODEL: str = "gpt-4-turbo-preview"
    LLM_TEMPERATURE: float = 0.7
    LLM_MAX_TOKENS: int = 4000

    # Analysis Settings
    MIN_PROFIT_MARGIN: float = 0.15  # 15%
    HIGH_RISK_THRESHOLD: int = 7  # 1-10 scale

    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()
