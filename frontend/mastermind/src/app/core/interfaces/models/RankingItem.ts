import { SafeUrl } from '@angular/platform-browser';

export interface RankingItem {
  rank: number;                 // posição no ranking
  avatar: string | SafeUrl | Blob; 
  nome: string;                 // username ou nome do jogador
  pontuacao: number;            // ajustado para bater com o HTML
  melhorTempo?: number;         // opcional
}