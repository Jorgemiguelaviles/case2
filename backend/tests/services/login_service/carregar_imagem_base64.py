import os
import base64

def carregar_imagem_base64(caminho_relativo):
    """
    Lê o arquivo do disco usando caminhos relativos ao projeto 
    e converte para string Base64.
    """
    if not caminho_relativo:
        return ""

    # 1. Pegamos o caminho de onde este arquivo .py está (ex: src/services/...)
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Subimos os níveis necessários para chegar na raiz do backend
    # Ajuste o número de '../' dependendo de quão profunda está essa service
    raiz_projeto = os.path.abspath(os.path.join(diretorio_atual, "../../"))

    # 3. Limpamos o caminho_relativo (removemos a barra inicial se houver)
    caminho_limpo = caminho_relativo.lstrip('/')
    
    # 4. Montamos o caminho final combinando a raiz com o caminho do banco
    caminho_completo = os.path.join(raiz_projeto, caminho_limpo)

    try:
        if os.path.exists(caminho_completo):
            with open(caminho_completo, "rb") as image_file:
                bn64 = base64.b64encode(image_file.read()).decode('utf-8')
                return f"data:image/jpeg;base64,{bn64}"
    except Exception as e:
        print(f"Erro ao ler arquivo: {e}")
    
    return ""