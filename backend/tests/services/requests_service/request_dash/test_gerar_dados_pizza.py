import uuid
from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import Session
from models.partida import Partida

def gerar_dados_pizza(dto, db: Session):
    try:
        # ===============================
        # 1. Função para tratar datas
        # ===============================
        def garantir_datetime(valor, padrao):
            if not valor:
                return padrao
            if isinstance(valor, datetime):
                return valor
            try:
                return datetime.strptime(str(valor).split('T')[0], "%Y-%m-%d")
            except:
                return padrao

        # ===============================
        # 2. Determinar período
        # ===============================
        primeiro_cadastro = db.query(func.min(Partida.tempo_partida)).scalar()
        ultimo_cadastro = db.query(func.max(Partida.tempo_partida)).scalar()

        inicio = garantir_datetime(dto.data_inicio, primeiro_cadastro or datetime(1970, 1, 1))
        fim = garantir_datetime(dto.data_fim, ultimo_cadastro or datetime.now())
        fim = fim.replace(hour=23, minute=59, second=59, microsecond=999999)

        # ===============================
        # 3. Contagem de vitórias e derrotas por dificuldade
        # ===============================
        niveis = ['Fácil', 'Médio', 'Difícil', 'Insano']
        vitorias_por_nivel = []
        derrotas_por_nivel = []

        for nivel in niveis:
            query = db.query(Partida).filter(Partida.dificuldade == nivel)

            if dto.tipo_filtro == 'meu':
                uid_bytes = dto.id_user_request.bytes if hasattr(dto.id_user_request, 'bytes') else uuid.UUID(str(dto.id_user_request)).bytes
                query = query.filter(Partida.id_usuario == uid_bytes)

            query = query.filter(Partida.tempo_partida >= inicio, Partida.tempo_partida <= fim)

            vitorias = query.filter(Partida.pontuacao_final > 0).count()
            derrotas = query.filter(Partida.pontuacao_final <= 0).count()

            vitorias_por_nivel.append(vitorias)
            derrotas_por_nivel.append(derrotas)

        # ===============================
        # 4. Dados por fatia da pizza
        # ===============================
        dados_por_fatia = [v + d for v, d in zip(vitorias_por_nivel, derrotas_por_nivel)]
        max_valor = max(dados_por_fatia) if dados_por_fatia else 1

        return {
            "labels": niveis,              # Cada fatia = dificuldade
            "data": dados_por_fatia,       # Total de partidas por dificuldade
            "max_valor": max_valor,        # Para escala do gráfico
            "periodo": {                   # Período usado para filtrar
                "de": inicio.strftime("%Y-%m-%d"),
                "ate": fim.strftime("%Y-%m-%d")
            }
        }

    except Exception as e:
        print(f"❌ ERRO NO SERVICE PIZZA: {str(e)}")
        return {
            "labels": ['Fácil', 'Médio', 'Difícil', 'Insano'],
            "data": [0, 0, 0, 0],
            "max_valor": 1,
            "periodo": {"de": None, "ate": None}
        }