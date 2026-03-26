import { Component, OnInit } from '@angular/core';
import { TrocarAbaService } from '../../core/services/navegation/trocar-aba.service';
import { DashboardService } from '../../core/services/api-services/dashboard-service/dashboard-service';
import { AuthService } from '../../core/services/api-services/auth-service/auth';
import { DashboardDataService } from '../../core/services/dashboard/dashboard';

@Component({
  selector: 'app-dashboards',
  templateUrl: './dashboards.html',
  styleUrls: ['./dashboards.css'],
  standalone: false,
})
export class DashboardsComponent implements OnInit {
  isBooting = true;
  isSwitchingTab = false;
  abaSelecionada: 'main' | 'ranking' | 'dashboard' = 'dashboard';

  filtrosAtuais: any = {
    tipo_filtro: 'meu',
    categoria: 'partidas',
    data_inicio: '',
    data_fim: ''
  };

  carregandoDados = false;

  constructor(
    private navigationService: TrocarAbaService,
    private dashboardService: DashboardService,
    private authService: AuthService,
    private dashboardDataService: DashboardDataService
  ) {}

  ngOnInit(): void {
    setTimeout(() => {
      this.isBooting = false;
    }, 1200);
    
    this.buscarDadosDoServidor(this.filtrosAtuais);
  }

  aoMudarFiltros(novosFiltros: any) {
    this.filtrosAtuais = novosFiltros;
  
    this.buscarDadosDoServidor(this.filtrosAtuais);
  }

  // Envio ajustado para JSON compatível com DashboardRequestSchema
  buscarDadosDoServidor(filtros: any) {
    this.carregandoDados = true;

    // Monta o objeto conforme esperado pelo backend
    const userId = this.authService.getUserId();
    if (!userId) {
      console.error('❌ Erro: Usuário não autenticado ou ID não encontrado.');
      this.carregandoDados = false;
      return;
    }

    const payload = {
      tipo_filtro: filtros.tipo_filtro || 'meu',
      categoria: filtros.categoria || 'partidas',
      data_inicio: filtros.data_inicio || undefined,
      data_fim: filtros.data_fim || undefined,
      id_user: userId
    };

   

    this.dashboardService.buscarRelatorios(payload).subscribe({
      next: (res: any) => {
        // Atualiza dados do dashboard
        this.dashboardDataService.setDados('pizza', res.response.pizza);
        this.dashboardDataService.setDados('barras', res.response.barras);
        this.dashboardDataService.setDados('tempo', res.response.tempo_partida);
   
        
        this.carregandoDados = false;
      },
      error: (err: any) => {
        console.error('🔥 Erro na requisição:', err);
        this.carregandoDados = false;
      }
    });
  }

  trocarAbaComEfeito(aba: 'main' | 'ranking' | 'dashboard') {
    this.abaSelecionada = aba;
    this.navigationService.navegarComEfeito(
      `/${aba}`,
      () => this.isSwitchingTab = true,
      () => this.isSwitchingTab = false
    );
  }
}