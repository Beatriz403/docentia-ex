from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    OPENAI_API_KEY: str
    DEBUG: bool = False
    APP_NAME: str = 'DocentIA API'

    class Config:
        env_file = '.env'

@lru_cache()
def get_settings():
    return Settings()
