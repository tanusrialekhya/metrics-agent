

from pydantic import BaseModel, Field


# Request model
class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=500
    )


# Response model
class ChatResponse(BaseModel):
    answer: str
    success: bool = True
