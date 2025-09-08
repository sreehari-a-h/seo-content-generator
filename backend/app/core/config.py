from pydantic import Field
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # App
    app_name: str = Field(default="AI SEO Drafts")
    environment: str = Field(default="development")
    frontend_origin: str = Field(default="http://localhost:5173")

    # Database
    database_url: str = Field(default="sqlite:///./data.db")

    # Auth
    google_oauth_client_id: str | None = Field(default=None)
    google_oauth_client_secret: str | None = Field(default=None)
    debug_auth: bool = Field(default=True)

    # Integrations
    openai_api_key: str | None = Field(default=None)
    ubersuggest_api_key: str | None = Field(default=None)
    ubersuggest_api_host: str | None = Field(default="ubersuggest-keyword-research.p.rapidapi.com")

    # Google Service Account JSON (path or inline JSON)
    google_service_account_json: str | None = Field(default=None)

    # Cost control
    max_drafts_per_day: int = Field(default=10)

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


