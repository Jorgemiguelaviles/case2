from pydantic import BaseModel, field_validator
import json
from typing import List, Dict, Any
from uuid import UUID


class ResultadoPartidaValidator(BaseModel):
    id_partida: UUID
    dificuldade: str
    tempo_partida: int
    venceu: bool
    historico_tentativas: List[List[str]]
    historico_feedback: List[Dict[str, int]]

    # 🔹 Parse de JSON vindo como string (FormData)
    @field_validator('historico_tentativas', 'historico_feedback', mode='before')
    @classmethod
    def parse_json_strings(cls, value: Any):
        if isinstance(value, str):
            try:
                parsed = json.loads(value)
            except json.JSONDecodeError:
                raise ValueError("Formato JSON inválido para o histórico.")

            if not isinstance(parsed, (list, dict)):
                raise ValueError("Estrutura inválida no histórico.")

            return parsed
        return value

    # 🔹 Converter string → bool
    @field_validator('venceu', mode='before')
    @classmethod
    def parse_bool_string(cls, value: Any):
        if isinstance(value, str):
            if value.lower() not in ['true', 'false']:
                raise ValueError("Valor inválido para 'venceu'. Use true ou false.")
            return value.lower() == 'true'
        return value

    # 🔹 Validar dificuldade
    @field_validator('dificuldade')
    @classmethod
    def validar_dificuldade(cls, v):
        dificuldades_validas = ['facil', 'medio', 'dificil']
        if v not in dificuldades_validas:
            raise ValueError(f'Dificuldade inválida. Use: {dificuldades_validas}')
        return v

    # 🔹 Validar tempo
    @field_validator('tempo_partida')
    @classmethod
    def validar_tempo(cls, v):
        if v < 0:
            raise ValueError("Tempo de partida não pode ser negativo.")
        return v

    # 🔹 Validação estrutural do histórico
    @field_validator('historico_tentativas')
    @classmethod
    def validar_tentativas(cls, v):
        if not v:
            raise ValueError("Histórico de tentativas não pode ser vazio.")

        for tentativa in v:
            if not isinstance(tentativa, list):
                raise ValueError("Cada tentativa deve ser uma lista.")
        return v

    @field_validator('historico_feedback')
    @classmethod
    def validar_feedback(cls, v):
        for item in v:
            if not isinstance(item, dict):
                raise ValueError("Feedback inválido.")
            if 'pretos' not in item and 'brancos' not in item:
                raise ValueError("Feedback deve conter 'pretos' ou 'brancos'.")
        return v