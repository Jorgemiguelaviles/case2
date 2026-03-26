import { Component, OnInit } from '@angular/core';
import { TrocarAbaService } from '../../core/services/navegation/trocar-aba.service';
import { RankingService } from '../../core/services/api-services/ranking-service/ranking.service';
import { RankingItem } from '../../core/interfaces/models/RankingItem';

@Component({
  selector: 'app-ranking',
  templateUrl: './ranking.html',
  styleUrls: ['./ranking.css'],
  standalone: false,
})
export class RankingComponent implements OnInit {
  abaSelecionada: 'main' | 'ranking' | 'dashboard' = 'ranking';
  
  isBooting = true;
  isSwitchingTab = false;
  isLoadingData = true;
  

  rankingCompleto: RankingItem[] = [];
  top3: RankingItem[] = [];
  restoDoTop10: RankingItem[] = [];

  // Defina aqui o caminho para sua imagem de rosto padrão
  public defaultAvatar = '/images/default-avatar.png'; 

  constructor(
    private navigationService: TrocarAbaService,
    private rankingService: RankingService
  ) {}

  ngOnInit(): void {
    this.carregarDadosRanking();
    setTimeout(() => { this.isBooting = false; }, 1200);
  }

handleImageError(event: any) {
  const imgElement = event.target as HTMLImageElement;
  
  // Se o erro aconteceu na própria imagem padrão, usamos um fallback em Base64 ou paramos
  if (imgElement.src.includes(this.defaultAvatar)) {
    // Fallback final: um pixel transparente ou um SVG simples em string
    imgElement.src = 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7';
    return;
  }

  imgElement.src = this.defaultAvatar;
}

private carregarDadosRanking(): void {
  this.isLoadingData = true;

  this.rankingService.verifica_ranking().subscribe({
    next: (response: any) => {
     
      const listaBruta = response.ranking || [];
   
      // Faz o mapeamento correto da API para o que o HTML espera
      this.rankingCompleto = listaBruta.map((item:any) => ({
        rank: item?.posicao,                // antes era player.rank
        nome: item?.username,               // antes era player.nome
        pontuacao: item?.pontuacao,         // permanece igual
        avatar: item?.avatar && item.avatar !== '' ? item.avatar : this.defaultAvatar,
        melhorTempo: item?.melhorTempo || '--'  // caso queira exibir o tempo
      }));

      this.top3 = this.rankingCompleto.slice(0, 3);
      this.restoDoTop10 = this.rankingCompleto.slice(3, 10);

      this.isLoadingData = false;
    },
    error: (err) => {
      console.error('Erro ao buscar ranking:', err);
      this.isLoadingData = false;
    }
  });
}

  trocarAbaComEfeito(aba: 'main' | 'ranking' | 'dashboard') {
    this.abaSelecionada = aba;
    this.navigationService.navegarComEfeito(`/${aba}`, 
      () => this.isSwitchingTab = true, 
      () => this.isSwitchingTab = false
    );
  }
}