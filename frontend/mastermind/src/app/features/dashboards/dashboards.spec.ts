import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { DashboardsComponent } from './dashboards.component';
import { TrocarAbaService } from '../../core/services/navegation/trocar-aba.service';
import { DashboardService } from '../../core/services/api-services/dashboard-service/dashboard-service';
import { AuthService } from '../../core/services/api-services/auth-service/auth';
import { DashboardDataService } from '../../core/services/dashboard/dashboard';
import { of, throwError } from 'rxjs';
import { NO_ERRORS_SCHEMA } from '@angular/core';

describe('DashboardsComponent', () => {
  let component: DashboardsComponent;
  let fixture: ComponentFixture<DashboardsComponent>;
  
  // Spies das dependências
  let navServiceSpy: jasmine.SpyObj<TrocarAbaService>;
  let dashApiSpy: jasmine.SpyObj<DashboardService>;
  let authServiceSpy: jasmine.SpyObj<AuthService>;
  let dashDataSpy: jasmine.SpyObj<DashboardDataService>;

  beforeEach(async () => {
    navServiceSpy = jasmine.createSpyObj('TrocarAbaService', ['navegarComEfeito']);
    dashApiSpy = jasmine.createSpyObj('DashboardService', ['buscarRelatorios']);
    authServiceSpy = jasmine.createSpyObj('AuthService', ['getUserId']);
    dashDataSpy = jasmine.createSpyObj('DashboardDataService', ['setDados']);

    await TestBed.configureTestingModule({
      declarations: [DashboardsComponent],
      providers: [
        { provide: TrocarAbaService, useValue: navServiceSpy },
        { provide: DashboardService, useValue: dashApiSpy },
        { provide: AuthService, useValue: authServiceSpy },
        { provide: DashboardDataService, useValue: dashDataSpy }
      ],
      // NO_ERRORS_SCHEMA evita erros com componentes filhos (filtros, gráficos) que não declaramos aqui
      schemas: [NO_ERRORS_SCHEMA]
    }).compileComponents();

    fixture = TestBed.createComponent(DashboardsComponent);
    component = fixture.componentInstance;
  });

  it('deve inicializar o boot e buscar dados iniciais no ngOnInit', fakeAsync(() => {
    authServiceSpy.getUserId.and.returnValue('user-123');
    dashApiSpy.buscarRelatorios.and.returnValue(of({ response: {} }));

    component.ngOnInit();
    
    expect(component.isBooting).toBeTrue();
    expect(dashApiSpy.buscarRelatorios).toHaveBeenCalled();

    // Avança o timeout de 1200ms do isBooting
    tick(1200);
    expect(component.isBooting).toBeFalse();
  }));

  it('deve interromper a busca se o userId não for encontrado', () => {
    authServiceSpy.getUserId.and.returnValue(null);
    spyOn(console, 'error');

    component.buscarDadosDoServidor({});

    expect(component.carregandoDados).toBeFalse();
    expect(console.error).toHaveBeenCalledWith(jasmine.stringMatching('Usuário não autenticado'));
  });

  it('deve atualizar o DashboardDataService em caso de sucesso na API', () => {
    const mockRes = {
      response: {
        pizza: { labels: ['A'], valores: [10] },
        barras: { labels: ['B'], data: [20], max_valor: 50 },
        tempo_partida: { labels: ['C'], datasets: [] }
      }
    };
    
    authServiceSpy.getUserId.and.returnValue('user-123');
    dashApiSpy.buscarRelatorios.and.returnValue(of(mockRes));

    component.aoMudarFiltros({ tipo_filtro: 'todos' });

    expect(dashDataSpy.setDados).toHaveBeenCalledWith('pizza', mockRes.response.pizza);
    expect(dashDataSpy.setDados).toHaveBeenCalledWith('barras', mockRes.response.barras);
    expect(dashDataSpy.setDados).toHaveBeenCalledWith('tempo', mockRes.response.tempo_partida);
    expect(component.carregandoDados).toBeFalse();
  });

  it('deve tratar erro da API corretamente', () => {
    authServiceSpy.getUserId.and.returnValue('user-123');
    dashApiSpy.buscarRelatorios.and.returnValue(throwError(() => new Error('Erro de Conexão')));
    spyOn(console, 'error');

    component.buscarDadosDoServidor({});

    expect(component.carregandoDados).toBeFalse();
    expect(console.error).toHaveBeenCalled();
  });

  it('deve chamar o serviço de navegação ao trocar de aba', () => {
    component.trocarAbaComEfeito('ranking');
    
    expect(component.abaSelecionada).toBe('ranking');
    expect(navServiceSpy.navegarComEfeito).toHaveBeenCalledWith(
      '/ranking',
      jasmine.any(Function),
      jasmine.any(Function)
    );
  });
});