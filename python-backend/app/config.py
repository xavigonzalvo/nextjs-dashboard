import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    """Application settings"""
    app_name: str = "Finance Buddy API"
    debug: bool = False
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Database settings (for future use)
    database_url: str = ""
    
    # CORS settings
    allowed_origins: list = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
    class Config:
        env_file = ".env"

settings = Settings()