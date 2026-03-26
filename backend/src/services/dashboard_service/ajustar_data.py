from datetime import datetime
from services.validators.dashboard.data_validator import DashboardRequestValidator

# Função pra definir defaults
def ajustar_datas(dto: DashboardRequestValidator):
    # Se não vier data_fim, usa hoje
    if not dto.data_fim:
        dto.data_fim = datetime.now().strftime("%Y-%m-%d")
    
    # Se não vier data_inicio, usa a “época Unix” (01/01/1970) como Easter Egg
    if not dto.data_inicio:
        dto.data_inicio = "1970-01-01"
    
    return dto