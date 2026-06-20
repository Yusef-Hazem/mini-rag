
from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings) :
    
    PROJECT_NAME : str
    PROJECT_VERSION :str
    KEY : str
    
    FILE_ALLOWED_TYPES : list
    FILE_MAX_SIZE :int
    FILE_DEFAULT_CHUNK_SIZE : int
    
    MONGODB_URL :str
    MONGODB_DATABASE :str
    
    class Config:
        env_file ='.env'

def get_settings() :
    return Settings()