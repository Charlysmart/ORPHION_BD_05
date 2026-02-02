from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    databaseurl: str

    class Config:
        env_file = ".env"