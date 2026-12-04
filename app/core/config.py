# here to write configuration class for the application, which will be used to load environment variables and manage application settings

from functools import lru_cache # for caching the configuration instance to avoid reloading environment variables multiple times
from pathlib import Path # for working with file paths, which is used to locate the .env file
from pydantic_settings import BaseSettings, SettingsConfigDict # for creating a settings class that can load environment variables and validate their types

BASE_DIR = Path(__file__).resolve().parents[2] # the base directory of the application, which is used to locate the .env file

class Settings(BaseSettings):
    app_name: str = "Enterprise IT Support Agentic RAG Copilot"
    app_env: str = "development"
    openai_api_key: str = "" # it's secret and should be set in the .env file, which is used for generating responses and embeddings 
    tavily_api_key: str = ""
    pinecone_api_key: str = ""
    pinecone_index_name: str = "fde-it-support-rag"
    pinecone_namespace: str = "company-it-kb"
    embedding_model: str = "text-embedding-3-small"
    openai_model: str = "gpt-4o-mini"
    top_k: int = 4
    max_retries: int = 1 # to break our loop if the model is not able to answer the question, which is used for retrying failed requests 
    admin_api_key: str = "change-me" # default password for the admin API key, which should be changed in production for security reasons
    audit_db_path: str = str(BASE_DIR / "data" / "audit.db") # the path to the audit database file, which is used for logging user queries and model responses
    upload_dir: str = str(BASE_DIR / "uploads") # in industry to use cloud service here optionally, which is used for storing uploaded files
    sample_kb_dir: str = str(BASE_DIR / "data" / "sample_kb")

    model_config = SettingsConfigDict(env_file=str(BASE_DIR / ".env"), extra="ignore")



@lru_cache
def get_settings() -> Settings:
    return Settings()