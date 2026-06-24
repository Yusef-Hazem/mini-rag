from ..VectorInerface import VectorInerface 
import logging
from qdrant_client import QdrantClient 
from qdrant_client.models import VectorParams  ,Record
from ..VectorEnums import DistanceMethodEnums 

class QuadrantDB (VectorInerface) :
    
    def __init__ (self ,db_path :str , distance_method :str =None   ) :
        
        self.db_path = db_path
        self.distance_method = None 
        
        self.client = None
        
        if distance_method == DistanceMethodEnums.COSINE.value :
            self.distance_method = DistanceMethodEnums.COSINE.value
        elif distance_method == DistanceMethodEnums.DOT.value :
            self.distance_method = DistanceMethodEnums.DOT.value 
            
        
        self.logger = logging.getLogger(__name__) 
        
    
    def connect (self , )  -> None:
        self.client  = QdrantClient(url = self.db_path)
    
    
    def disconnect (self , ) :
        self.client = None 
    
    
    
    def is_collection_existed (self ,collection_name :str ) -> bool :
        return self.client.collection_exists(collection_name=collection_name)
    
    
    def list_all_collections (self, )  -> List:
        return self.client.get_collections()
    
    
    
    def get_collection(self , collection_name :str ) -> dict :
        return self.client.get_collection(collection_name=collection_name)
    
    
    def delete_collection(self , collection_name :str) :
        if self.is_collection_existed(collection_name=collection_name) :
            self.client.delete_collection(collection_name=collection_name)
    
    
    
    def create_collection(self , collection_name :str , 
                          embedding_size : int ,
                          do_reset : int ) :
        
        if do_reset == 1:
            _= self.delete_collection(collection_name=collection_name)
         
        if not self.is_collection_existed(collection_name=collection_name) :
            _ = self.client.create_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(size = embedding_size , 
                                            distance= self.distance_method)
            )
            return True
    
        return False 
    
        
    
    
    
    def insert_one(self , collection_name :str , 
                   text : str, 
                   vector : list , 
                   meta_data : dict  = None,
                   record_id :str =None ) : 
        
        if not self.is_collection_existed(collection_name=collection_name) :
            self.logger.error("You are insering vector in not existed collection")
            return False
        try :
            _ = self.client.upload_records(
                collection_name=collection_name ,
                records= Record(vector= vector , 
                                payload= {
                                    "text" : text  , "meta_data" :meta_data}),
            )
            
        except Exception as e :
            self.logger.error(f"error while inserting : {e}") 
            return False
        return True
    
    
    def insert_many(self, collection_name: str, texts: list, 
                          vectors: list, 
                          metadata: list = None, 
                          record_ids: list = None, 
                          batch_size: int = 50):
        
        if not self.is_collection_existed(collection_name=collection_name) :
            self.logger.error ("collection not existed , can't insert ")
            return False
        
        if metadata is None :
            metadata = [None]*len(texts)
        if record_ids is None :
            record_ids = [None] *len(texts)
            
        for i in range(0,len(texts) , batch_size) :
            batch_end = i+batch_size
            
            batch_texts = texts[i:batch_end]
            batch_vectors = vectors[i:batch_end] 
            batch_metadata = metadata[i:batch_end]
            
            
            batch_records = [ Record(vector= batch_vectors[x],
                                     payload= {"text" : batch_texts[x]  , "meta_data" :batch_metadata[x]})
                            for x in range(len(batch_texts))]
            
            try : 
                _ = self.client.upload_records(collection_name=collection_name,
                                               records=batch_records)
            except Exception as e:
                self.logger.error(f"Error while inserting batch: {e}")
                return False
            
            return True            
        
        
        
    
    
      
    
    def search_by_vector(self, collection_name: str, 
                         vector: list, limit: int):
        
        if not self.is_collection_existed(collection_name=collection_name) :
            self.logger.error("You are searching vector in not existed collection")
            return False
            
            
        return self.client.search(
            collection_name=collection_name ,
            query_vector=vector , 
            limit=limit
        )
        
        
        