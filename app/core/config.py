from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str = "postgresql://user:password@localhost/dbname" # Default or from .env

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
