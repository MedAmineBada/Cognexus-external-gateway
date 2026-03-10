from pydantic_settings import BaseSettings

class EnvFile(BaseSettings):
    GEMINI_API_KEY: str

    class Config:
        env_file = ".env"

env = EnvFile()