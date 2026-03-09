from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    project_name: str = "AI Software Factory API"
    env: str = "development"
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    database_url: str = "postgresql+psycopg://app:app@db:5432/app"
    api_cors_origins: str = "http://localhost:3000"

    api_secret_key: str = "change-me"
    api_access_token_expire_minutes: int = 60


settings = Settings()
