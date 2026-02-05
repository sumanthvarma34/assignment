from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = Field(default="sqlite:///./app.db", alias="DATABASE_URL")
    cors_origins: str = Field(default="http://localhost:5173", alias="CORS_ORIGINS")

    def cors_list(self) -> list[str]:
        # comma-separated support
        return [x.strip() for x in self.cors_origins.split(",") if x.strip()]


settings = Settings()
