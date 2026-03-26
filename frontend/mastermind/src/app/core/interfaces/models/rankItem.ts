export interface RankingItem {
  rank: number;        // posição no ranking
  nome: string;        // username mapeado
  pontuacao: number;   // pontos do jogador
  avatar: string;      // url do avatar
  melhorTempo?: string; // opcional, se quiser exibir tempo
}