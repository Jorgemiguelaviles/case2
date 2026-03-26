export interface CadastroResponseData {
  id_usuario: string;
  message: string;
  nome: string;  
  email: string; 
  token?: string; 
}

export interface CadastroResponse {
  response: CadastroResponseData;
}

export interface ApiErrorResponse {
  error: {
    detail: string | Array<{ msg: string }>;
  };
}