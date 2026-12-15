
from pydantic import BaseModel, Field, field_validator


class TicketRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Support ticket text")

    @field_validator("text")
    @classmethod
    def validate_text(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Ticket text cannot be empty or contain only spaces.")

        return value


class PredictionResponse(BaseModel):
    category: str
    priority: str
    confidence: float = Field(ge=0.0, le=1.0)


class BatchTicketRequest(BaseModel):
    tickets: list[TicketRequest] = Field(..., min_length=1)


class BatchPredictionResponse(BaseModel):
    predictions: list[PredictionResponse]
    total: int
