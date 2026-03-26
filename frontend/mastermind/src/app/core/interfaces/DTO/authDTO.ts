export interface LoginRequestDTO {
  username: string;
  senha: string;
}

export interface LoginResponseDTO {
  response: {
    token: string;
    user: {
      email: string,
      id_user: string,
      nome: string
    };
  };
}