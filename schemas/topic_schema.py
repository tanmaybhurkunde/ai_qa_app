from pydantic import BaseModel, Field
from typing import List


class TopicExplanation(BaseModel):

    evidence_sufficient: bool = Field(
        description="Whether the retrieved context sufficiently supports the answer."
    )

    topic: str = Field(
        description="Only the name of the requested technical concept."
    )

    definition: str = Field(
        description="A concise definition supported by retrieved context."
    )

    use_cases: List[str] = Field(
        description="Practical applications supported by retrieved context. Empty if insufficient."
    )

    tools: List[str] = Field(
        description="Relevant technologies supported by retrieved context. Empty if insufficient."
    )

    difficulty: str = Field(
        description="Learning difficulty: Beginner, Intermediate, or Advanced."
    )