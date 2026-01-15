from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    SECRET_KEY: str
    APP_NAME: str = "FastAPI Boilerplate"
    APP_DESCRIPTION: str = "A boilerplate project for FastAPI applications."
    APP_VERSION: str = "v1"
    DEBUG: bool = False
    DATABASE_URL: str = "sqlite:///./test.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Config()
