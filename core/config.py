from pydantic_settings import BaseSettings
from pydantic import SecretStr, ConfigDict


class Settings(BaseSettings):
    LLM_MODEL: str = "llama-3.1-8b-instant"
    GROQ_API_KEY: SecretStr 
    TAVILY_API_KEY: SecretStr 
    NUM_RETRIES: int = 2

    class Config:
        env_file = ".env"

settings = Settings()


