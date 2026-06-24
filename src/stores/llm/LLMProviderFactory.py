from .LLMEnum import LLMEnum
from .providers import CohereProvider, OpenAiProvider
class LLMProviderFactory:
    
    def __init__ (self, config :dict) :
        self.config =config 
 
    def create (self , provider :str ) :
        if provider  == LLMEnum.OPENAI.value :
            return OpenAiProvider(
                    api_key = self.config.OPENAI_API_KEY,
                    api_url = self.config.OPENAI_API_URL
                    
                )
            
            
        
        if provider == LLMEnum.COHERE.value :
            return CohereProvider (
                api_key = self.config.COHERE_API_KEY,
            )
        
        return None