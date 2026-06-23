from enum import Enum
from xmlrpc.client import SYSTEM_ERROR


class LLEnum( Enum) :
    
    OPENAI ="OPENAI"
    COHERE = "COHERE"
    
    
    
class OpenAIEnums( Enum) :
    
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"