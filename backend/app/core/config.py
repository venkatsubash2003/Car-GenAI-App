from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    APP_NAME: str = "Car Suggestion AI"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"

    HOST: str = "0.0.0.0"
    PORT: int = 8000

    HF_TOKEN: str
    HF_MODEL_ID: str = "mistralai/Mistral-Small-3.1-24B-Instruct-2503"

    TOP_K_RESULTS: int = 5
    DATA_FILE: str = "./cars.csv"


settings = Settings()