from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    VERSION: str
    SQLITE_URL: str

    class Config:
        env_file = ".env"