from collections import Counter

def avalia_tentativa(lista_validada: list[str], gabarito: list[str]):
    pinos_branco = 0
    pinos_cinzas = 0

    # Passo 1: cor correta na posição correta
    sobras_gabarito = []
    sobras_tentativa = []

    for t, g in zip(lista_validada, gabarito):
        if t == g:
            pinos_branco += 1
        else:
            sobras_tentativa.append(t)
            sobras_gabarito.append(g)

    # Passo 2: cor correta na posição errada
    contagem_gabarito = Counter(sobras_gabarito)

    for cor in sobras_tentativa:
        if contagem_gabarito.get(cor, 0) > 0:
            pinos_cinzas += 1
            contagem_gabarito[cor] -= 1  # evita contar duas vezes a mesma cor

    venceu_partida = (pinos_branco == len(gabarito))
  

    return {
        "pinos_branco": pinos_branco,
        "pinos_cinzas": pinos_cinzas,
        "venceu_partida": venceu_partida
    }