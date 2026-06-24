from fastapi import FastAPI
from routes import base ,data , check_model
from motor.motor_asyncio import AsyncIOMotorClient
from helpers.config import get_settings
from stores.llm.LLMProviderFactory import LLMProviderFactory




app = FastAPI()

async def startup_db_client() :
    settings = get_settings()
    
    app.mongo_conn = AsyncIOMotorClient(settings.MONGODB_URL)
    app.db_client =app.mongo_conn[settings.MONGODB_DATABASE]
    llm_provider_factory=LLMProviderFactory(settings)
    
    #generation
    app.generation_client = llm_provider_factory.create(settings.GENERATION_BACKEND)
    app.generation_client.set_generation_model(settings.GENERATION_MODEL_ID)
    
    
    #embedding
    app.embedding_client = llm_provider_factory.create(settings.EMBEDDING_BACKEND)
    app.embedding_client.set_embedding_model(model_id = settings.EMBEDDING_MODEL_ID , 
                                             embedding_size = settings.EMBEDDING_MODEL_SIZE)



async def shutdown_db_client():
    app.mongo_conn.close()


app.router.on_startup.append(startup_db_client)
app.router.on_shutdown.append(startup_db_client)

app.include_router(base.base_router)
app.include_router(data.data_router)
app.include_router(check_model.llm_check_router)
