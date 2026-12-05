from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_name_or_path: str = "redmadrobot-rnd/rubert-base-pii-ner"
    model_version: str = "v1.0.0-hf"
    confidence_threshold: float = 0.70
    max_text_length: int = 10_000
    token_map_ttl_seconds: int = 300

    class Config:
        env_file = ".env"


settings = Settings()