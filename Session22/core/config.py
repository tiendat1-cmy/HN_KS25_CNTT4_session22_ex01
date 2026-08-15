from pydantic_settings import SettingsConfigDict, BaseSettings
# from pydantic import BaseModel

class Setting(BaseSettings):
    SECRET_KEY: str 
    ALGORITHMS: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DATABASE_URL: str 
    
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
        case_sensitive=True
    )

setting = Setting()