from pydantic import BaseModel, Field


class RequestSchema(BaseModel):
    question: str = Field(
        max_length=100,
        description="Please rephrase your question to max of 100 characters.",
    )
    mode: str
    user_name: str
    chat_id: str
