"""
This module defines the environment variable configuration for the application.
"""
from pydantic_settings import BaseSettings

class EnvFile(BaseSettings):
    """
    Defines the environment variables required by the application.
    """
    GEMINI_API_KEY: str
    GEMINI_MODEL: str

    GROQ_API_KEY: str
    GROQ_MODEL: str

    CLOUDINARY_CLOUD_NAME:str
    CLOUDINARY_API_KEY: str
    CLOUDINARY_API_SECRET: str

    class Config:
        """
        Specifies the location of the environment file.
        """
        env_file = ".env"

env = EnvFile()
"""An instance of the environment variable configuration."""