from ..LLMInterface import LLMInterface 
from ..LLMEnum import CohereEnums ,DocumentTypeEnum
import logging
import cohere 

class CohereProvider(LLMInterface) :
    
    def __init__ (self, api_key :str ,  
                  default_input_max_chars :int =1000 , 
                  default_generation_max_output_tokens :int =1000 ,
                  default_generation_temperature: float = 0.1 ) :

        self.api_key = api_key
        self.default_input_max_chars = default_input_max_chars
        self.default_generation_max_output_tokens = default_generation_max_output_tokens
        self.default_generation_temperature = default_generation_temperature
        
        self.geration_model_id = None
        self.embedding_model_id = None
        self.embedding_size = None
        
        
        self.client = cohere.Client(api_key= self.api_key )
        
        self.logger = logging.getLogger(__name__)
    
    
    def set_generation_model(self , model_id :str) :
        self.geration_model_id = model_id
        
        
    def set_embedding_model(self , model_id :str , embedding_size : int) :
        self.embedding_model_id =   model_id
        self.embedding_size = embedding_size
        
            
    def process_text(self, text : str) :
        return text[:self.default_input_max_chars].strip()
    

    def generate_text(self , prompt :str ,
                    chat_history : list = [] ,
                    max_output_token :int  = None ,
                    temperature :float =None ):
        
        if not self.client :
            self.logger.error("Cohere Client for Cohere was not set")
            return None
        
        if not self.geration_model_id :
            self.logger.error("Embedding model id for Cohere was not set")
            return None
        
        
        max_output_token = max_output_token if max_output_token is not None else self.default_generation_max_output_tokens
        temperature = temperature if temperature is not None else self.default_generation_temperature
    
        
        response  = self.client.chat(
             model= self.geration_model_id , 
             chat_history = chat_history ,
             message = self.process_text(prompt),
             temperature = temperature,
             max_tokens = max_output_token
        )
        
        if not response or not response.text :
            self.logger.error("Error while generating text with CoHere ")
        
        return response.text
        
        
      
    def embed_text (self , text :str , document_type :str =None ) :
        if not self.client :
            self.logger.error("Cohere Client  was not set")
            return None
        
        if not self.embedding_model_id :
            self.logger.error("Embedding model id for Cohere was not set")
            return None
        
        input_type = CohereEnums.DOCUMENT
        if document_type == DocumentTypeEnum.QUERY :
            input_type == CohereEnums.QUERY
            
        response = self.client.embed(
            model = self.embedding_model_id,
            texts = [self.process_text(text)],
            input_type = input_type ,
            embedding_type = ["float"]
        )
        
        
        
        if not response or not response.embeddings or not response.embeddings.float:
            self.logger.error("Error while Embedding using cohere ")
            return None
        
        return response.embeddings.float[0]
    
      
        
        
    def construct_prompt(self , prompt :str , role :str) :
        return {
            "role" :role ,
            "content" : self.process_text(prompt)
        }