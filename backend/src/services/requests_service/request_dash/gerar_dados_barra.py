import uuid
from sqlalchemy import Float, cast, func
from datetime import datetime
from sqlalchemy.orm import Session
from models.partida import Partida

def gerar_dados_barra(dto, db: Session):
    try:
        # ===============================
        # 1. TRATAMENTO DE DATAS
        # ===============================
        def garantir_datetime(valor, padrao):
            """Converte string para datetime ou usa valor padrão."""
            if not valor:
                return padrao
            if isinstance(valor, datetime):
                return valor
            try:
                return datetime.strptime(str(valor).split('T')[0], "%Y-%m-%d")
            except:
                return padrao

        # Usa o que veio do DTO ou, se não veio, pega mínimo/máximo do banco
        inicio = garantir_datetime(dto.data_inicio, db.query(func.min(Partida.tempo_partida)).scalar() or datetime(1970, 1, 1))
        fim = garantir_datetime(dto.data_fim, db.query(func.max(Partida.tempo_partida)).scalar() or datetime.now())
        fim = fim.replace(hour=23, minute=59, second=59, microsecond=999999)

        # ===============================
        # 2. MÉTRICA
        # ===============================
        if dto.categoria == 'partidas':
            coluna_metrica = func.count(Partida.id_partida)
        else:
            coluna_metrica = func.max(cast(Partida.pontuacao_final, Float))

        niveis = ['Fácil', 'Médio', 'Difícil', 'Insano']
        resultados_data = []

        for nivel in niveis:
            query = db.query(coluna_metrica).filter(Partida.dificuldade == nivel)

            # ===============================
            # 3. FILTRO POR USUÁRIO (MEU)
            # ===============================
            if dto.tipo_filtro == 'meu':
                uid_bytes = dto.id_user_request.bytes if hasattr(dto.id_user_request, 'bytes') else uuid.UUID(str(dto.id_user_request)).bytes
                query = query.filter(Partida.id_usuario == uid_bytes)

            # ===============================
            # 4. FILTRO DE DATAS
            # ===============================
            query = query.filter(Partida.tempo_partida >= inicio)
            query = query.filter(Partida.tempo_partida <= fim)

            valor = query.scalar() or 0
            resultados_data.append(int(valor))

        # ===============================
        # 5. LIMITES DO GRÁFICO
        # ===============================
        max_v = max(resultados_data) if resultados_data else 10
        limit_grafico = int(max_v * 1.2) if max_v > 0 else 10

        return {
            "labels": niveis,
            "data": resultados_data,
            "max_valor": limit_grafico,
            "periodo": {"de": inicio.strftime("%Y-%m-%d"), "ate": fim.strftime("%Y-%m-%d")}
        }

    except Exception as e:
        print(f"❌ ERRO NO SERVICE BARRA: {str(e)}")
        raise e