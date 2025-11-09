from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --- Database (async SQLAlchemy) ---
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@127.0.0.1:5432/offersAdmin"

    # --- App network ---
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 5000
    DEBUG: bool = True

    # --- Logging (NEW) ---
    LOG_LEVEL: str = "INFO"  # DEBUG / INFO / WARNING / ERROR
    LOG_FILE: str = "logs/litestar_svc.log"  # створимо автоматично
    LOG_MAX_BYTES: int = 5_000_000  # ~5 MB
    LOG_BACKUP_COUNT: int = 3  # скільки ротацій тримати


settings = Settings()
