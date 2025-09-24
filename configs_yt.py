from typing import ClassVar
from pydantic_settings import BaseSettings
from sqlalchemy.orm import declarative_base

class Settings(BaseSettings):
    DB_URL: str = "sqlite:///base_teste_1.db"
    DBBaseModel: ClassVar = declarative_base()


settings = Settings()