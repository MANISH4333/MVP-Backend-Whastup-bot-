"""
Tenar Bot — Configuration & Secrets
Owner: Manish (Backend Lead)

Production: All secrets loaded from Azure Key Vault via Managed Identity.
Local dev:  Copy .env.example → .env and fill in values.
"""

from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env", env_file_encoding="utf-8")

    # ── App ───────────────────────────────────────────────────────────────────
    ENVIRONMENT: str = "development"
    APP_VERSION: str = "1.0.0"

    # ── WhatsApp (Meta Cloud API v18.0) ───────────────────────────────────────
    WHATSAPP_VERIFY_TOKEN: str = "dummy_verify_token"
    WHATSAPP_ACCESS_TOKEN: str = "dummy_access_token"
    WHATSAPP_PHONE_NUMBER_ID: str = "dummy_phone_number_id"
    WHATSAPP_API_VERSION: str = "v18.0"

    # ── Azure OpenAI ──────────────────────────────────────────────────────────
    AZURE_OPENAI_API_KEY: str = "dummy_openai_key"
    AZURE_OPENAI_ENDPOINT: str = "https://your-resource.openai.azure.com/"
    AZURE_OPENAI_DEPLOYMENT: str = "gpt-4o"
    AZURE_OPENAI_API_VERSION: str = "2024-02-01"

    # ── Azure Blob Storage ────────────────────────────────────────────────────
    AZURE_STORAGE_ACCOUNT_NAME: str = "dummy_storage"
    AZURE_STORAGE_ACCOUNT_KEY: str = "dummy_storage_key"
    AZURE_STORAGE_JOBS_CONTAINER: str = "tenar-jobs"
    AZURE_STORAGE_FILES_CONTAINER: str = "tenar-files"

    # ── Streamlit Dashboard ───────────────────────────────────────────────────
    STREAMLIT_DASHBOARD_PASSWORD: str = "dummy_password"


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
