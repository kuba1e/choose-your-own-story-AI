from typing import List, Annotated
from pydantic_settings import BaseSettings
from pydantic import AfterValidator
# import os


def parse_allowed_origins(v: str) -> List[str]:
    return v.split(',') if v else []

class Settings(BaseSettings):
    API_PREFIX:str = '/api'
    DEBUG:bool = False
    DATABASE_URL: str = ''
    ALLOWED_ORIGINS: Annotated[str, AfterValidator(parse_allowed_origins)] = ''
    OPENAI_API_KEY:str = ''
    BASE_DEEPSEEK_URL: str =''
    DEEPSEEK_API_KEY: str = ''
    #
    # def __init__(self, **values):
    #     super().__init__(**values)
    #     if not self.DEBUG:
    #         db_user = os.getenv("DB_USER")
    #         db_password = os.getenv("DB_PASSWORD")
    #         db_host = os.getenv("DB_HOST")
    #         db_port = os.getenv("DB_PORT")
    #         db_name = os.getenv("DB_NAME")
    #         self.DATABASE_URL = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"

    class Config:
        env_file= '.env'
        env_file_encoding = 'utf-8'
        case_sensitive = True


settings = Settings()