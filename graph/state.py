from pydantic import BaseModel, Field
from typing import List

class ResearchState(BaseModel):
    query: str = Field(description = "The user query")
    research_notes: str = Field(description = "Contains information about the query researched from web")
    draft: str = Field(description = "Contains draft written by the writer")
    score: int = Field(description = "Score for the draft rated by critic from 1 to 10")
    retries: int = Field(description = "Number of times the Writer has rewritten the draft")
    improvements: List[str] = Field(description = "What can be improved?")
    strengths: List[str] = Field(description = "What are good in the draft")

# class WriterState(BaseModel):
#     research_notes: str = Field(description = "Contains information about the query researched from web")
#     draft: str = Field(description = "Contains draft written by the writer")
#     score: int = Field(description = "Score for the draft rated by critic from 1 to 10")
#     retries: int = Field(description = "Number of times the Writer has rewritten the draft")
#     critic: List[str] = Field(description = "What can be improved?")
#     strengths: List[str] = Field(description = "What are good in the draft")

# class CriticState(BaseModel):
#     draft: str = Field(description = "Contains draft written by the writer")
#     score: int = Field(description = "Score for the draft rated by critic from 1 to 10")
#     retries: int = Field(description = "Number of times the Writer has rewritten the draft")
#     critic: List[str] = Field(description = "What can be improved?")
#     strengths: List[str] = Field(description = "What are good in the draft")

class CriticOutputState(BaseModel):
    score: int = Field(description = "Score for the draft rated by critic from 1 to 10")
    improvements: List[str] = Field(description = "List of improvements to be made in the draft")
    strengths: List[str] = Field(description = "List of strengths that the model has")

def create_initial_state(query: str) -> ResearchState:

    return ResearchState(query = query,
                         research_notes = "",
                         draft = "",
                         retries = 0,
                         score = 0,
                         improvements = [],
                         strengths = [])
