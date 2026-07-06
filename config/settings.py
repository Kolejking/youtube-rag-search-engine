"""
Application configuration.

Loads environment variables using Pydantic Settings.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from the .env file.
    """

    GROQ_API_KEY: str

    EMBEDDING_MODEL: str = "BAAI/bge-small-en-v1.5"

    LLM_MODEL: str = "llama-3.3-70b-versatile"

    LOG_LEVEL: str = "INFO"

    FAISS_INDEX_PATH: str = "vectorstore/faiss_db"

    SECRET_KEY: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()