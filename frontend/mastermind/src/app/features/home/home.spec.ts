import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { HomeComponent } from './home.component';
import { TrocarAbaService } from '../../core/services/navegation/trocar-aba.service';
import { HomeService } from '../../core/services/api-services/home-service/home.service';
import { AuthService } from '../../core/services/api-services/auth-service/auth';
import { of } from 'rxjs';
import { NO_ERRORS_SCHEMA } from '@angular/core';

describe('HomeComponent', () => {
  let component: HomeComponent;
  let fixture: ComponentFixture<HomeComponent>;
  
  // Spies das dependências
  let navServiceSpy: jasmine.SpyObj<TrocarAbaService>;
  let authServiceSpy: jasmine.SpyObj<AuthService>;
  let homeServiceSpy: jasmine.SpyObj<HomeService>;

  beforeEach(async () => {
    navServiceSpy = jasmine.createSpyObj('TrocarAbaService', ['navegarComEfeito']);
    authServiceSpy = jasmine.createSpyObj('AuthService', ['getUserId']);
    homeServiceSpy = jasmine.createSpyObj('HomeService', ['verifica_dados_usuario']);

    await TestBed.configureTestingModule({
      declarations: [HomeComponent],
      providers: [
        { provide: TrocarAbaService, useValue: navServiceSpy },
        { provide: AuthService, useValue: authServiceSpy },
        { provide: HomeService, useValue: homeServiceSpy }
      ],
      schemas: [NO_ERRORS_SCHEMA] // Ignora componentes filhos como <app-jogo> no HTML
    }).compileComponents();

    fixture = TestBed.createComponent(HomeComponent);
    component = fixture.componentInstance;
  });

  it('deve ser criado', () => {
    expect(component).toBeTruthy();
  });

  it('deve buscar dados do usuário e configurar a rota de jogo padrão no ngOnInit', fakeAsync(() => {
    const mockRes = { nome: 'Jorge', primeira_vez: false };
    authServiceSpy.getUserId.and.returnValue('123');
    homeServiceSpy.verifica_dados_usuario.and.returnValue(of(mockRes));

    component.ngOnInit();
    tick(1); // Resolve o subscribe

    expect(component.nomeUsuario).toBe('Jorge');
    expect(component.rota).toBe('/mastermind/seleciona-dificuldade');
    
    // Testa o timer do boot
    expect(component.isBooting).toBeTrue();
    tick(1200);
    expect(component.isBooting).toBeFalse();
  }));

  it('deve alterar a rota para /tutorial se for a primeira vez do usuário', fakeAsync(() => {
    const mockRes = { nome: 'Novo Usuário', primeira_vez: true };
    authServiceSpy.getUserId.and.returnValue('456');
    homeServiceSpy.verifica_dados_usuario.and.returnValue(of(mockRes));

    component.ngOnInit();
    tick(1);

    expect(component.rota).toBe('/tutorial');
  }));

  it('deve gerenciar a troca de abas com efeito visual', () => {
    component.trocarAbaComEfeito('dashboard');

    expect(component.abaSelecionada).toBe('dashboard');
    expect(navServiceSpy.navegarComEfeito).toHaveBeenCalledWith(
      '/dashboard',
      jasmine.any(Function),
      jasmine.any(Function)
    );
  });

  it('deve inicializar com valores padrão corretos', () => {
    expect(component.soundMuted).toBeFalse();
    expect(component.isSwitchingTab).toBeFalse();
  });
});