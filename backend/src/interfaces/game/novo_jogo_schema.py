from typing import List

from pydantic import BaseModel, Field

class NovoJogoResponse(BaseModel):
    id_partida: str
    lista_cores: List[str]
    n_de_espacos: int