from .providers.QuadrantDB import QuadrantDB
from .VectorEnums import VectorDBEnums
from ..controllers import BaseController

class VectorProviderFactory :
    
    def __init__(self , config ):
        self.config = config 
        self.controller = BaseController()
        
    def create(self , provider ) :
        
        db_path = self.controller.get_vector_db_path(self.config.VECTOR_DB_PATH) 
        
        if provider == VectorDBEnums.QDRANT.value :
            self.client = QuadrantDB(db_path= db_path,
                                     distance_method=self.config.VECTOR_DB_DISTANCE_METHOD)
                    
    
        return None