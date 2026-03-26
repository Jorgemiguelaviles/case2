import uuid
from sqlalchemy import func, cast, Float
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models.partida import Partida

def gerar_dados_tempo(dto, db: Session, labels_tempo: list = []):
    """
    Gera dados para o gráfico de tempo (linha), tratando datas, filtros e preenchendo buracos.
    """
    try:
        # ===============================
        # 1. TRATAMENTO DE DATAS (Padrões se None)
        # ===============================
        inicio = dto.data_inicio or datetime(1970, 1, 1)
        fim = dto.data_fim or datetime.now()
        fim = fim.replace(hour=23, minute=59, second=59, microsecond=999999)

        # ===============================
        # 2. Determinar o formato de agrupamento
        # ===============================
        # Se labels_tempo tiver formato mensal, usa %b/%y, senão %d/%m
        is_mensal = any("/" in str(l) and not str(l)[0].isdigit() for l in labels_tempo)
        formato_sql = "%b/%y" if is_mensal else "%d/%m"

        # ===============================
        # 3. Definir métrica
        # ===============================
        if dto.categoria == 'partidas':
            coluna_metrica = func.count(Partida.id_partida)
            label_dataset = "Partidas Jogadas"
            unidade = "partidas"
        else:
            coluna_metrica = func.max(cast(Partida.pontuacao_final, Float))
            label_dataset = "Melhor Pontuação"
            unidade = "pontos"

        # ===============================
        # 4. Construir a query
        # ===============================
        query = db.query(
            func.date_format(Partida.tempo_partida, formato_sql).label('periodo'),
            coluna_metrica.label('valor')
        )

        if dto.tipo_filtro == 'meu':
            uid_bytes = dto.id_user_request.bytes if hasattr(dto.id_user_request, 'bytes') else uuid.UUID(str(dto.id_user_request)).bytes
            query = query.filter(Partida.id_usuario == uid_bytes)

        query = query.filter(Partida.tempo_partida.between(inicio, fim))
        resultados = query.group_by('periodo').all()

        # ===============================
        # 5. Mapear resultados e preencher buracos
        # ===============================
        mapa_resultados = {r.periodo: float(r.valor) if r.valor else 0 for r in resultados}

        dados_finais = [mapa_resultados.get(label, 0.0) for label in labels_tempo]

        # ===============================
        # 6. Cálculo da média do período
        # ===============================
        media = sum(dados_finais) / len(dados_finais) if dados_finais else 0

        return {
            "labels": labels_tempo,
            "datasets": [
                {
                    "label": label_dataset,
                    "data": dados_finais,
                    "borderColor": "#00f2ff",
                    "backgroundColor": "rgba(0, 242, 255, 0.1)",
                    "fill": True
                }
            ],
            "media_periodo": round(media, 2),
            "unidade": unidade,
            "periodo": {
                "de": inicio.strftime("%Y-%m-%d"),
                "ate": fim.strftime("%Y-%m-%d")
            }
        }

    except Exception as e:
        print(f"❌ ERRO NO SERVICE TEMPO: {str(e)}")
        # Retorna estrutura padrão para não quebrar o front
        return {
            "labels": labels_tempo,
            "datasets": [
                {
                    "label": "Partidas Jogadas",
                    "data": [0 for _ in labels_tempo],
                    "borderColor": "#00f2ff",
                    "backgroundColor": "rgba(0, 242, 255, 0.1)",
                    "fill": True
                }
            ],
            "media_periodo": 0,
            "unidade": "partidas",
            "periodo": {
                "de": inicio.strftime("%Y-%m-%d"),
                "ate": fim.strftime("%Y-%m-%d")
            }
        }