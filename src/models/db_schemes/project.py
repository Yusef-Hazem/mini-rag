
from pydantic import BaseModel ,Field , field_validator ,ConfigDict
from typing import Optional
from bson.objectid import ObjectId

class Project(BaseModel) :
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
                    )
    
    
    id: Optional[ObjectId] = Field(default=None, alias="_id")
    # _id : Optional[ObjectId]  
    project_id :str = Field(..., min_length=1)
    
    @field_validator('project_id')
    
    def validate_project_id (cls , value) :
        if not value.isalnum() :
            raise ValueError('project_id must be alphanumeric')
        
        return value
    
    
    # class Config :
    #     arbitrary_types_allowed = True
    #     # populate_by_name=True,
       