from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str
    DEBUG: bool
    JSON_DB_PATH: str
    LOG_LEVEL: str

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()

print(f"App: {settings.APP_NAME} | Debug: {settings.DEBUG} | DB: {settings.JSON_DB_PATH}")