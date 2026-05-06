from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "salefollow-ai"
    APP_ENV: str = "dev"
    DEBUG: bool = True

    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    LLM_API_KEY: str | None = None
    LLM_BASE_URL: str | None = None
    LLM_MODEL: str | None = None

    EMBEDDING_API_KEY: str | None = None
    EMBEDDING_BASE_URL: str | None = None
    EMBEDDING_MODEL: str | None = None

    # 告诉 pydantic-settings：这个 Settings 类应该怎么读取配置
    model_config = SettingsConfigDict(
        env_file=".env",  # 读取的配置文件路径
        env_file_encoding="utf-8",  # 读取配置文件时的编码
        extra="ignore",  # 如果配置文件里有 Settings 类中没有定义的字段，就忽略它，不报错。
    )


@lru_cache  # 缓存，避免重复读取配置文件
def get_settings() -> Settings:
    return Settings()


settings = get_settings()