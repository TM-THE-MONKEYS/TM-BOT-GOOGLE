from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    # Gemini
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.0-flash-lite"

    # Evolution API (WhatsApp)
    evolution_api_url: str = "http://evolution-api:8080"
    evolution_api_key: str = ""
    evolution_instance: str = "bot-agenda"

    # Google Calendar
    google_credentials_path: str = str(BASE_DIR / "credentials.json")
    google_token_path: str = str(BASE_DIR / "token.json")

    # App
    webhook_secret: str = ""
    debug: bool = False

    model_config = SettingsConfigDict(
        env_file=[
            str(BASE_DIR / ".env"),
            str(BASE_DIR / ".venv" / ".env"),
        ],
        env_file_encoding="utf-8",
        extra="ignore",
        # Aliases para compatibilidade com chave legada GEMINAI_API_KEY
        populate_by_name=True,
    )

    def model_post_init(self, __context):
        import os
        if not self.gemini_api_key:
            self.gemini_api_key = os.getenv("GEMINAI_API_KEY", "")


settings = Settings()
