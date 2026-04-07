from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Database
    database_url: str = "postgresql+asyncpg://jobradar:jobradar_dev@localhost:5432/jobradar"

    # LLM
    llm_model: str = "deepseek/deepseek-chat"
    llm_api_key: str = ""

    # Embedding
    embedding_model: str = "BAAI/bge-large-zh-v1.5"

    model_config = {"env_file": ".env"}


settings = Settings()
