export interface DashboardRequestPayload {
  tipo_filtro?: 'meu' | 'todos' | 'ranking';
  categoria?: string; // ex: "partidas"
  data_inicio?: string; // formato "YYYY-MM-DD"
  data_fim?: string;    // formato "YYYY-MM-DD"
  id_user?: string;     // UUID do usuário
}