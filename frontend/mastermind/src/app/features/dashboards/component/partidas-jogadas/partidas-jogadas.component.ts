import { AfterViewInit, Component, OnDestroy } from '@angular/core';
import { Chart, registerables } from 'chart.js';
import { DashboardDataService } from '../../../../core/services/dashboard/dashboard';
import { Subscription } from 'rxjs';

Chart.register(...registerables);

@Component({
  selector: 'app-partidas-jogadas',
  standalone: false,
  templateUrl: './partidas-jogadas.html',
  styleUrl: './partidas-jogadas.css',
})
export class PartidasJogadasComponent implements AfterViewInit, OnDestroy {
  pieChart?: Chart;
  barChart?: Chart;
  
  // Guardamos as assinaturas para cancelar ao destruir o componente
  private subBarras?: Subscription;
  private subPizza?: Subscription;

  constructor(private dashboardService: DashboardDataService) {}

  ngAfterViewInit(): void {
    // ESCUTA AUTOMÁTICA: Toda vez que o setDados for chamado no service, isso aqui roda
    this.subBarras = this.dashboardService.barras$.subscribe(dados => {
      if (dados) {
     
        this.renderBarChart(dados);
      }
    });

    this.subPizza = this.dashboardService.pizza$.subscribe(dados => {
      if (dados) {
    
        this.renderPieChart(dados);
      }
    });
  }

  ngOnDestroy(): void {
    this.subBarras?.unsubscribe();
    this.subPizza?.unsubscribe();
  }

  private renderBarChart(dados: any): void {
    const canvas = document.getElementById('barChart') as HTMLCanvasElement | null;
    if (!canvas) return;
    if (this.barChart) this.barChart.destroy();

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    this.barChart = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: dados.labels,
        datasets: [{
          label: 'Partidas',
          data: dados.data,
          backgroundColor: dados.cores || ['#00ff88', '#00ccff', '#ffcc00', '#ff3366']
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false, // Ajuda a manter o layout do seu HTML
        plugins: { legend: { display: false } },
        scales: {
          x: { ticks: { color: '#fff' } },
          y: { ticks: { color: '#fff' } }
        }
      }
    });
  }

  private renderPieChart(dados: any): void {
    const canvas = document.getElementById('pieChart') as HTMLCanvasElement | null;
    if (!canvas) return;
    if (this.pieChart) this.pieChart.destroy();

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    this.pieChart = new Chart(ctx, {
      type: 'pie',
      data: {
        labels: dados.labels,
        datasets: [{
          data: dados.data,
          backgroundColor: dados.cores || ['#00ff00', '#00fff2','#bbff00', '#ff0000']
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { labels: { color: '#fff' } }
        }
      }
    });
  }
}