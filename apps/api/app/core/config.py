from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    project_name: str = "AI Software Factory API"
    environment: str = Field(default="development", validation_alias=AliasChoices("ENVIRONMENT", "ENV"))
    api_host: str = "0.0.0.0"
    api_port: int = 8000

    database_url: str = Field(
        default="postgresql+psycopg://betterair:CHANGE_THIS@db:5432/betterair_db",
        validation_alias=AliasChoices("DATABASE_URL"),
    )
    allowed_origins: str = Field(
        default="http://localhost:3000,http://localhost",
        validation_alias=AliasChoices("ALLOWED_ORIGINS", "API_CORS_ORIGINS"),
    )

    secret_key: str = Field(default="change-me", validation_alias=AliasChoices("SECRET_KEY", "API_SECRET_KEY"))
    api_access_token_expire_minutes: int = 60


settings = Settings()
