def gerar_pontuacao(qtd_tentativas: int, foi_vitoria: bool, tempo_partida: int, dificuldade: str):
    """
    Recebe os dados já convertidos e calcula a pontuação final.
    """
    pontuacao_final = 0
    
    if foi_vitoria:
        pontuacao_final += 100 # Base de vitória
        
        # Bônus por Tentativas
        if qtd_tentativas <= 3: pontuacao_final += 50
        elif qtd_tentativas <= 5: pontuacao_final += 30
        elif qtd_tentativas <= 7: pontuacao_final += 10
        
        # Bônus por Tempo (segundos)
        if tempo_partida < 60: pontuacao_final += 30
        elif tempo_partida < 120: pontuacao_final += 20
        elif tempo_partida < 180: pontuacao_final += 10
        
        # Bônus por Dificuldade
        dificuldade_map = {"Fácil": 10, "Médio": 20, "Difícil": 30, "Insano": 40}
        pontuacao_final += dificuldade_map.get(dificuldade, 0)
    else:
        # Se for derrota, aplica a penalidade
        pontuacao_final -= 20
        
    return pontuacao_final