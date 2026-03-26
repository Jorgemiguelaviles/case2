from services.login_service.carregar_imagem_base64 import carregar_imagem_base64

def formatar_ranking_para_front(ranking_objetos):
    lista_final = []

    for index, partida in enumerate(ranking_objetos):
        # Avatar
        avatar_data = ""
        if partida.usuario and partida.usuario.path_avatar:
            avatar_data = carregar_imagem_base64(partida.usuario.path_avatar)

        # Pontuação e nome
        username = partida.usuario.nome if partida.usuario else "Jogador Misterioso"
        pontuacao = int(partida.pontuacao_final) if partida.pontuacao_final else 0

        lista_final.append({
            "posicao": index + 1,
            "username": username,
            "pontuacao": pontuacao,
            "avatar": avatar_data
        })

    return lista_final  # ⚡ retorna lista direta