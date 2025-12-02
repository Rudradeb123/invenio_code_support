from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "ERP Software"
    API_V1_STR: str = "/api/v1"
    MASTER_DATABASE_URL: str = "postgresql://postgres:Eimpnmp%402000@localhost:5432/postgres"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    DB_HOST: str = "localhost"
    DB_USER: str = "postgres"
    DB_PASSWORD: str ="Eimpnmp%402000"

    class Config:
        env_file = ".env"


settings = Settings()
