import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { GraficosDeTempoComponent } from './graficos-de-tempo.component';
import { DashboardDataService } from '../../../../core/services/dashboard/dashboard';
import { BehaviorSubject } from 'rxjs';
import { ElementRef } from '@angular/core';

describe('GraficosDeTempoComponent', () => {
  let component: GraficosDeTempoComponent;
  let fixture: ComponentFixture<GraficosDeTempoComponent>;
  let dashboardServiceSpy: jasmine.SpyObj<DashboardDataService>;
  
  // Criamos um BehaviorSubject para simular o fluxo de dados do serviço
  const mockTempo$ = new BehaviorSubject<any>(null);

  beforeEach(async () => {
    const spy = jasmine.createSpyObj('DashboardDataService', [], {
      tempo$: mockTempo$.asObservable()
    });

    await TestBed.configureTestingModule({
      declarations: [GraficosDeTempoComponent],
      providers: [
        { provide: DashboardDataService, useValue: spy }
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(GraficosDeTempoComponent);
    component = fixture.componentInstance;
    dashboardServiceSpy = TestBed.inject(DashboardDataService) as jasmine.SpyObj<DashboardDataService>;
  });

  it('deve ser criado', () => {
    expect(component).toBeTruthy();
  });

  it('deve chamar renderChart quando novos dados forem emitidos', fakeAsync(() => {
    // Simulamos que o ViewChild (canvas) existe
    const mockCanvas = document.createElement('canvas');
    component.canvasRef = new ElementRef(mockCanvas);
    
    // Espionamos o método privado/interno (usando 'any' para acessar)
    const renderSpy = spyOn<any>(component, 'renderChart').and.callThrough();

    // Simulamos a emissão de dados do Back
    const mockDados = {
      labels: ['19/03', '20/03'],
      datasets: [{ label: 'Partidas', data: [1, 2] }]
    };
    
    mockTempo$.next(mockDados);
    fixture.detectChanges(); // Aciona ngAfterViewInit

    // O componente tem um setTimeout(() => ..., 0), o tick(1) resolve isso
    tick(1);

    expect(renderSpy).toHaveBeenCalledWith(mockDados);
    expect(component.chart).toBeDefined(); // Verifica se o Chart.js instanciou
  }));

  it('deve destruir o gráfico anterior antes de criar um novo (evitar vazamento de memória)', fakeAsync(() => {
    const mockCanvas = document.createElement('canvas');
    component.canvasRef = new ElementRef(mockCanvas);
    
    // Primeiro render
    mockTempo$.next({ labels: ['A'], datasets: [{ data: [1] }] });
    tick(1);
    const primeiroChart = component.chart;
    spyOn(primeiroChart!, 'destroy');

    // Segundo render
    mockTempo$.next({ labels: ['B'], datasets: [{ data: [2] }] });
    tick(1);

    expect(primeiroChart?.destroy).toHaveBeenCalled();
  }));

  it('deve cancelar a subscrição ao destruir o componente', () => {
    fixture.detectChanges();
    const subSpy = spyOn((component as any).subTempo, 'unsubscribe');
    
    component.ngOnDestroy();
    
    expect(subSpy).toHaveBeenCalled();
  });

  it('não deve renderizar se o canvasRef não estiver disponível', () => {
    // @ts-ignore: removendo o canvas para testar a proteção
    component.canvasRef = undefined;
    
    const result = (component as any).renderChart({ labels: [], datasets: [] });
    
    expect(result).toBeUndefined();
    expect(component.chart).toBeUndefined();
  });
});