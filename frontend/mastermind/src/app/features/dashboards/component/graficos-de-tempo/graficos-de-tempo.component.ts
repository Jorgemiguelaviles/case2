import { Component, AfterViewInit, ElementRef, ViewChild, OnDestroy } from '@angular/core';
import { Chart, registerables } from 'chart.js';
import { DashboardDataService } from '../../../../core/services/dashboard/dashboard';
import { Subscription } from 'rxjs';

Chart.register(...registerables);

@Component({
  selector: 'app-graficos-de-tempo',
  standalone: false,
  templateUrl: './graficos-de-tempo.html',
  styleUrls: ['./graficos-de-tempo.css'],
})
export class GraficosDeTempoComponent implements AfterViewInit, OnDestroy {
  @ViewChild('chartCanvas') canvasRef!: ElementRef<HTMLCanvasElement>;
  
  chart?: Chart;
  private subTempo?: Subscription;

  // 1. MUDANÇA ESSENCIAL: De private para public para o HTML acessar
  constructor(public dashboardService: DashboardDataService) {}

  ngAfterViewInit(): void {
    this.subTempo = this.dashboardService.tempo$.subscribe(dados => {
   
      if (dados) {
        // Pequeno timeout para garantir que o DOM renderizou o canvas antes do Chart.js agir
        setTimeout(() => this.renderChart(dados), 0);
      }
    });
  }

private renderChart(dados: any): void {
    if (!this.canvasRef) return;
    const ctx = this.canvasRef.nativeElement.getContext('2d');
    if (!ctx) return;

    if (this.chart) {
      this.chart.destroy();
    }

    this.chart = new Chart(ctx, {
      type: 'line',
      data: {
        labels: dados.labels, // ['19/03', '20/03', ...]
        // Mapeamos o array que vem do back para garantir o estilo visual do jorgeTech
        datasets: dados.datasets.map((ds: any) => ({
          ...ds,
          tension: 0.4, // Mantém a curva suave
          pointBackgroundColor: '#fff',
          pointRadius: 4,
          borderWidth: 3
        }))
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: '#000',
            titleColor: '#00f2ff',
            bodyColor: '#fff',
            borderColor: '#00f2ff',
            borderWidth: 1
          }
        },
        scales: {
          x: { 
            grid: { display: false }, 
            ticks: { color: '#fff' } 
          },
          y: { 
            beginAtZero: true,
            // Importante: Como o dado de exemplo é 2, o stepSize evita decimais
            ticks: { 
              color: '#fff',
              stepSize: 1 
            },
            grid: { color: 'rgba(255, 255, 255, 0.1)' } 
          }
        }
      }
    });
  }
  ngOnDestroy(): void {
    this.subTempo?.unsubscribe();
  }
}