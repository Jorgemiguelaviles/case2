from pydantic import BaseModel, Field

# 1. Os dados da jogada em si
class FeedbackData(BaseModel):
    cinza: int = Field(..., example=2)
    brancos: int = Field(..., example=1)
    vitoria: bool = Field(..., example=False)
