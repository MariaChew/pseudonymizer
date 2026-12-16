from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_name_or_path: str = "cointegrated/rubert-tiny2"
    model_version: str = "v1.0.0-rubert-tiny2-ner-v1"
    confidence_threshold: float = 0.70
    max_text_length: int = 50_000
    token_map_ttl_seconds: int = 300

    class Config:
        env_file = ".env"


settings = Settings()
