export interface NovoJogoRequest {
  id_usuario: string;
  dificuldade: string;
}

// Interface que reflete o seu BaseModel do Python
export interface NovoJogoResponse {
  response: {
    id_partida: string;
    lista_cores: string[];
    n_de_espacos: number;
  };
}