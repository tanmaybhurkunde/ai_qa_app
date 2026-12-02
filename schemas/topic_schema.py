from pydantic import BaseModel, Field
from typing import List

class TopicExplanation(BaseModel):
    topic:str = Field(description="Only the name of the requested technical concept.") 
    definition: str = Field(description="A concise definition of the technical concept.")
    use_cases: List[str] = Field(description="At least three practical real-world applications.")