from fastapi import FastAPI , APIRouter ,Depends ,Request
import os
from helpers.config import get_settings ,Settings


llm_check_router= APIRouter(
    prefix = '/api/llm',
    tags = ['api_llm']
)

@llm_check_router.get('/check')
async def check_gen_llm (  request : Request ,
                         app_settings:Settings = Depends (get_settings)) :
    
    generation_client = request.app.generation_client

    prompt = "Can you give me a simple example?"
    chat_history=[
            {"role": "USER", "message": "Hello!"},
            {"role": "CHATBOT", "message": "Hi! How can I help you today?"},
            {"role": "USER", "message": "What is Python?"},
            {"role": "CHATBOT", "message": "Python is a programming language."}
        ]


    resualt = generation_client.generate_text(
        prompt= prompt , 
        chat_history=chat_history  ,
        max_output_token= app_settings.DEFAULT_GENERATION_MAX_OUTPUT_TOKENS,
        temperature= app_settings.DEFAULT_GENERATION_TEMPERATURE  
    )
    return{
        'Answer' :resualt
        
    }

