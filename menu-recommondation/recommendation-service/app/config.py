from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # LLM backend selection
    llm_provider: str = "mock"

    # Google Gemini
    google_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash"

    # OpenAI
    openai_api_key: str = ""

    # Ollama
    ollama_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.1"

    # AWS Bedrock
    aws_region: str = "us-east-1"

    # Downstream service URLs
    user_service_url: str = "http://localhost:8082"
    menu_service_url: str = "http://localhost:8081"
    search_service_url: str = "http://localhost:8083"


settings = Settings()
