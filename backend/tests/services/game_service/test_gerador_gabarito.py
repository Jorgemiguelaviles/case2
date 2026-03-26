import random

def gerador_gabarito(n_cores: int, qtd_slots: int, cores_disponiveis: list[str]):


    # gera gabarito com repetição (padrão Mastermind)
    gabarito = random.choices(cores_disponiveis, k=qtd_slots)

    

    return gabarito