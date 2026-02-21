from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # Keycloak configuration
    KEYCLOAK_SERVER_URL: str = "http://localhost:8080"
    KEYCLOAK_REALM: str = "est-sale"
    KEYCLOAK_CLIENT_ID: str = "ent-backend"
    KEYCLOAK_CLIENT_SECRET: str = "ton-client-secret-ici"
    
    # API configuration
    API_PORT: int = 8000
    API_HOST: str = "0.0.0.0"
    DEBUG: bool = True
    
    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()