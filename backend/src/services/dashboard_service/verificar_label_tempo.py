from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta # Biblioteca padrão para lidar com meses

def verificar_label_tempo(data_inicio: str, data_fim: str):
    try:
        d1 = datetime.strptime(data_inicio, "%Y-%m-%d")
        d2 = datetime.strptime(data_fim, "%Y-%m-%d")
        diferenca_dias = (d2 - d1).days
    except (ValueError, TypeError):
        d2 = datetime.now()
        d1 = d2 - timedelta(days=6)
        diferenca_dias = 6

    labels_tempo = []

    # 1. CASO LONGO PERÍODO (> 30 dias) -> Geramos labels de Meses Dinâmicos
    if diferenca_dias > 30:
        data_atual = d1
        # Enquanto a data que estamos processando for menor ou igual à data fim
        while data_atual <= d2:
            # Formato "Mês/Ano" (ex: Jan/26) para não confundir anos diferentes
            label = data_atual.strftime("%b/%y") 
            labels_tempo.append(label)
            
            # Pula para o primeiro dia do próximo mês
            data_atual += relativedelta(months=1)
            
        return labels_tempo

    # 2. CASO PERÍODO CURTO (até 30 dias) -> Geramos labels de Dias Dinâmicos
    for i in range(diferenca_dias + 1):
        data_ponto = d1 + timedelta(days=i)
        label = data_ponto.strftime("%d/%m")
        labels_tempo.append(label)

    return labels_tempo