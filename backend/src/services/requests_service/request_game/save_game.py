from datetime import datetime, timedelta
import uuid
from sqlalchemy.orm import Session
from models.partida import Partida
from models.rodada import Rodada
from models.tentativa_posicao import TentativasPosicao

def salvar_resultado_completo_db(db: Session, dados_validados, pontos):
    # --- CORREÇÃO DO UUID ---
    id_partida = dados_validados.id_partida
    
    # Se já for um objeto UUID, pegamos os bytes. Se for string, convertemos primeiro.
    if isinstance(id_partida, uuid.UUID):
        id_bytes = id_partida.bytes
    else:
        id_bytes = uuid.UUID(str(id_partida)).bytes

    # 1. Buscar a Partida
    partida = db.query(Partida).filter(Partida.id_partida == id_bytes).first()
    if not partida:
        raise Exception("Partida não encontrada no banco de dados.")

    # 2. Atualizar dados da Partida
    partida.pontuacao_final = str(pontos)
    partida.max_rodada = str(len(dados_validados.historico_tentativas))
    partida.dificuldade = dados_validados.dificuldade

    # Tratamento de tempo (convertendo segundos para objeto Time/DateTime)
    segundos = dados_validados.tempo_partida 
    data_base = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    partida.tempo_partida = data_base + timedelta(seconds=segundos)

    rodadas_criadas = []

    # 3. Criar Rodadas e Tentativas
    for i in range(len(dados_validados.historico_tentativas)):
        # Ajuste: Garantir que pegamos a chave correta do feedback ('cinzas' ou 'pretos')
        feedback = dados_validados.historico_feedback[i]
        cores_rodada = dados_validados.historico_tentativas[i]
        
        # O log mostrou 'pinos_cinzas', certifique-se que o Pydantic mapeou para 'cinzas'
        p_cinzas = feedback.get('cinzas') or feedback.get('pinos_cinzas') or 0
        p_brancos = feedback.get('brancos') or feedback.get('pinos_branco') or 0

        nova_rodada = Rodada(
            id_partida=id_bytes,
            n_rodada=str(i + 1), 
            pretos=str(p_cinzas), 
            brancos=str(p_brancos)
        )
        
        db.add(nova_rodada)
        db.flush() # Gera o id_rodada para usar abaixo

        tentativas_da_rodada = []
        for idx, cor_pino in enumerate(cores_rodada):
            tentativa_pos = TentativasPosicao(
                id_rodada=nova_rodada.id_rodada,
                posicao=str(idx),
                cor=cor_pino
            )
            db.add(tentativa_pos)
            tentativas_da_rodada.append(tentativa_pos)

        rodadas_criadas.append({
            "rodada": nova_rodada,
            "tentativas": tentativas_da_rodada
        })

    try:
        db.commit()
        db.refresh(partida)
    except Exception as e:
        db.rollback()
        print(f"Erro ao comitar no banco: {e}")
        raise e
    
    return {
        "partida": partida,
        "detalhes_rodadas": rodadas_criadas
    }