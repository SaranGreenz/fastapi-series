from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    VERSION: str

    class Config:
        env_file = ".env"