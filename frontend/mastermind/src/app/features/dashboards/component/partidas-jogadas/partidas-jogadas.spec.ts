import { ComponentFixture, TestBed } from '@angular/core/testing';
import { PartidasJogadasComponent } from './partidas-jogadas.component';
import { DashboardDataService } from '../../../../core/services/dashboard/dashboard';
import { of, Subject } from 'rxjs';
import { Chart } from 'chart.js';

describe('PartidasJogadasComponent', () => {
  let component: PartidasJogadasComponent;
  let fixture: ComponentFixture<PartidasJogadasComponent>;
  let dashboardServiceMock: any;

  beforeEach(async () => {
    // Criamos os Subjects para mockar os observables do service
    const pizzaSubject = new Subject<any>();
    const barrasSubject = new Subject<any>();

    dashboardServiceMock = {
      pizza$: pizzaSubject.asObservable(),
      barras$: barrasSubject.asObservable(),
      pizzaSubject,
      barrasSubject,
    };

    await TestBed.configureTestingModule({
      declarations: [PartidasJogadasComponent],
      providers: [
        { provide: DashboardDataService, useValue: dashboardServiceMock }
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(PartidasJogadasComponent);
    component = fixture.componentInstance;

    // Mock Chart global
    spyOn(Chart.prototype as any, 'destroy').and.callFake(() => {});
    spyOn(window as any, 'Chart').and.callFake(() => ({}));
  });

  it('should create component', () => {
    expect(component).toBeTruthy();
  });

  it('should subscribe and render charts on ngAfterViewInit', () => {
    fixture.detectChanges();
    component.ngAfterViewInit();

    // Criar canvas falso
    const barCanvas = document.createElement('canvas');
    barCanvas.id = 'barChart';
    const pieCanvas = document.createElement('canvas');
    pieCanvas.id = 'pieChart';
    document.body.appendChild(barCanvas);
    document.body.appendChild(pieCanvas);

    const barData = { labels: ['A', 'B'], data: [1, 2], cores: ['#000', '#111'] };
    const pieData = { labels: ['X', 'Y'], data: [5, 10], cores: ['#222', '#333'] };

    // Emitimos dados para ver se os métodos de renderização são chamados
    (dashboardServiceMock.barrasSubject as Subject<any>).next(barData);
    (dashboardServiceMock.pizzaSubject as Subject<any>).next(pieData);

    expect(component.barChart).toBeDefined();
    expect(component.pieChart).toBeDefined();

    // Limpeza
    document.body.removeChild(barCanvas);
    document.body.removeChild(pieCanvas);
  });

  it('should unsubscribe on ngOnDestroy', () => {
    component.ngAfterViewInit();
    const spyBarras = spyOn(component['subBarras']!, 'unsubscribe');
    const spyPizza = spyOn(component['subPizza']!, 'unsubscribe');

    component.ngOnDestroy();

    expect(spyBarras).toHaveBeenCalled();
    expect(spyPizza).toHaveBeenCalled();
  });
});