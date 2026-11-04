"""
Application Configuration Module using Pydantic Settings
Loads environment variables from .env file or OS environment
"""

from typing import List, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import AliasChoices, Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", "../.env", "backend/.env"),
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # General App Settings
    APP_ENV: str = "development"
    APP_NAME: str = "Vietnamese Legal Chatbot NCKH"
    LOG_LEVEL: str = "INFO"
    SECRET_KEY: str = "default_secret_key_please_change"

    # Backend API Server
    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 8000
    BACKEND_WORKERS: int = 2
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8501"]

    # Qdrant Vector Database
    QDRANT_URL: Optional[str] = None  # Overrides host/REST port when provided
    QDRANT_HOST: str = "localhost"
    QDRANT_PORT: int = 6333
    QDRANT_GRPC_PORT: int = 6334
    QDRANT_COLLECTION_NAME: str = Field(
        default="legal_scoped_collection",
        validation_alias=AliasChoices("QDRANT_COLLECTION", "QDRANT_COLLECTION_NAME"),
    )
    QDRANT_API_KEY: Optional[str] = None
    QDRANT_TIMEOUT: int = Field(default=10, gt=0)

    # PostgreSQL Database
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "legal_nckh_db"
    POSTGRES_USER: str = "legal_admin"
    POSTGRES_PASSWORD: str = "secure_legal_password"
    DATABASE_URL: str = "postgresql+asyncpg://legal_admin:secure_legal_password@localhost:5432/legal_nckh_db"
    SYNC_DATABASE_URL: str = "postgresql://legal_admin:secure_legal_password@localhost:5432/legal_nckh_db"

    # Redis Cache
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: Optional[str] = None
    REDIS_URL: str = "redis://localhost:6379/0"

    # Embedding & Reranking Models
    EMBEDDING_MODEL_NAME: str = "BAAI/bge-m3"
    EMBEDDING_DEVICE: str = "cpu"
    EMBEDDING_BATCH_SIZE: int = 32
    EMBED_SERVING_URL: str = "http://localhost:8001/v1/embeddings"

    RERANKER_MODEL_NAME: str = "BAAI/bge-reranker-large"
    RERANKER_DEVICE: str = "cpu"
    RERANKER_BATCH_SIZE: int = 16
    TOP_K_RETRIEVAL: int = 20
    TOP_K_RERANK: int = 5

    # LLM / SLM Settings
    LLM_PROVIDER: str = "groq"  # groq | gemini | local_ollama | openai
    LLM_API_BASE: str = "http://localhost:11434/v1"
    LLM_MODEL_NAME: str = "qwen2.5:3b"
    LLM_TEMPERATURE: float = 0.1
    LLM_MAX_TOKENS: int = 1024

    OPENAI_API_KEY: Optional[str] = None
    OPENAI_BASE_URL: str = "https://api.groq.com/openai/v1"
    OPENAI_MODEL_NAME: str = "qwen/qwen3.8-27b"
    FALLBACK_TO_OPENAI: bool = True

    # Frontend
    FRONTEND_PORT: int = 8501
    BACKEND_API_URL: str = "http://localhost:8000/api/v1"


# Singleton instance
settings = Settings()
