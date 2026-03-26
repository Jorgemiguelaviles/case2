from pydantic import BaseModel
from typing import List, Optional

class RankingItem(BaseModel):
    posicao: int
    username: str
    pontuacao: int
    avatar: Optional[str] = None  # base64 ou url

class RankingResponse(BaseModel):
    ranking: List[RankingItem]

    class Config:
        json_schema_extra = {
            "example": {
                "ranking": [
                    {
                        "posicao": 1,
                        "username": "jorge",
                        "pontuacao": 1500,
                        "avatar": "base64_string"
                    },
                    {
                        "posicao": 2,
                        "username": "player2",
                        "pontuacao": 1200,
                        "avatar": None
                    }
                ]
            }
        }