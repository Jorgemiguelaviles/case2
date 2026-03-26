// O que o back retorna no sucesso do Login
export interface LoginResponse {
  response: {
    token: string;
    user_id: string;
    nome: string;
  };
}

// O que o back retorna quando dá erro (400, 401, 404, 422, 500)
export interface ApiError {
  error: {
    detail: string;
  };
}