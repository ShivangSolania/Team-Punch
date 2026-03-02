from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str = "changeme"
    LOG_LEVEL: str = "INFO"
    VIABILITY_K_CONSTANT: float = 0.05
    RISK_SCORE_THRESHOLD: float = 0.75

    class Config:
        env_file = ".env"


settings = Settings()
