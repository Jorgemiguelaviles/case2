from pydantic import BaseModel, validator
from typing import Optional
from uuid import UUID
from datetime import datetime


class DashboardRequestValidator(BaseModel):
    tipo_filtro: str
    id_user_request: UUID
    data_inicio: Optional[datetime] = None
    data_fim: Optional[datetime] = None
    categoria: Optional[str] = "partidas"

    @validator('tipo_filtro')
    def validar_tipo_filtro(cls, v):
        filtros_aceitos = ['meu', 'todos', 'ranking']
        if v not in filtros_aceitos:
            raise ValueError(f'Filtro inválido. Use: {filtros_aceitos}')
        return v

    @validator('categoria')
    def validar_categoria(cls, v):
        categorias_validas = ['partidas', 'pontuacao', 'geral_partidas', 'geral_pontuacao']
        if v not in categorias_validas:
            raise ValueError(f'Categoria inválida. Use: {categorias_validas}')
        return v

    @validator('data_fim')
    def validar_datas(cls, v, values):
        data_inicio = values.get('data_inicio')

        # Se uma vier, ambas devem vir
        if data_inicio and not v:
            raise ValueError('data_fim é obrigatória quando data_inicio é informada')
        if v and not data_inicio:
            raise ValueError('data_inicio é obrigatória quando data_fim é informada')

        # data_inicio não pode ser maior que data_fim
        if data_inicio and v and data_inicio > v:
            raise ValueError('data_inicio não pode ser maior que data_fim')

        return v