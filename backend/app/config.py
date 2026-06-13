from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    openrouter_api_key: str = ""
    local_model_base_url: str = "http://host.docker.internal:11434/v1"
    local_model_name: str = "ollama/llama3.1"
    heavy_model_name: str = "openrouter/anthropic/claude-3.5-sonnet"

    chroma_host: str = "chromadb"
    chroma_port: int = 8000


settings = Settings()