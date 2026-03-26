def avalia_dificuldade_quantidades(dificuldade:str):
    if dificuldade == 'facil':
        return{
            'n_de_cores':5,
            'n_de_espacos':3
        }

    elif dificuldade =='medio':
        return{
            'n_de_cores':6,
            'n_de_espacos':4
        }


    elif dificuldade == 'dificil':
        return{
            'n_de_cores':7,
            'n_de_espacos':4
        }


    elif dificuldade == 'insano':
        return{
            'n_de_cores':7,
            'n_de_espacos':5
        }