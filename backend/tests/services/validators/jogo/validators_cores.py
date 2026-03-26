import re
from typing import List
from pydantic import RootModel, field_validator

HEX_PATTERN = re.compile(r"^#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$")


class CorValidator(RootModel[List[str]]):

    @field_validator("root")
    @classmethod
    def validar_cores(cls, lista_cores: List[str]):
        if not lista_cores:
            raise ValueError("A lista de cores não pode estar vazia.")

        if len(lista_cores) > 10:
            raise ValueError("Número máximo de cores excedido (máx: 10).")

        cores_normalizadas = []

        for cor in lista_cores:
            if not isinstance(cor, str):
                raise ValueError("Todas as cores devem ser strings.")

            cor = cor.strip()

            if not HEX_PATTERN.match(cor):
                raise ValueError(f"A cor '{cor}' não é um hexadecimal válido.")

            cores_normalizadas.append(cor.upper())

        return cores_normalizadas