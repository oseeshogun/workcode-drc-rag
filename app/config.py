from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    langsmith_tracing: bool = False
    langsmith_api_key: str = ""

    deepseek_api_key: str = ""

    pinecone_api_key: str = ""

    pinecone_index_host: str = ""

    firebase_service_account_file: str = ""

    indexing_pwd: str = "----"

    model_config = SettingsConfigDict(env_file=".env")
