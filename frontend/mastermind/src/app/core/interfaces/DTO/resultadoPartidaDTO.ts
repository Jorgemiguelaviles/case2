export interface ResultadoPartidaRequest {
  id_partida: string;
  dificuldade: string;
  tempo_partida: number;
  venceu: string; // "true" ou "false" devido ao String()
  historico_tentativas: string; // JSON serializado
  historico_feedback: string;   // JSON serializado
}