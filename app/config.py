from re import S

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    STRIPE_SECRET_KEY: str

    # Nueva forma de Pydantic V2
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()