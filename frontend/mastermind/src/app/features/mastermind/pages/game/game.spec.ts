import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { Router } from '@angular/router';
import { GameComponent } from './game.component';
import { FormGameService } from '../../../../core/services/form-game/form-game.service';
import { of, throwError } from 'rxjs';
import { NO_ERRORS_SCHEMA } from '@angular/core';

describe('GameComponent', () => {
  let component: GameComponent;
  let fixture: ComponentFixture<GameComponent>;
  let formGameServiceSpy: jasmine.SpyObj<FormGameService>;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(async () => {
    const spyService = jasmine.createSpyObj('FormGameService', [
      'finalizarSession', 'setResultadoPartida', 'setTempoPartida', 
      'finalizarPartida', 'setPontuacao', 'setGabarito', 'ativarSession'
    ], {
      isSessionAtiva: true
    });
    const spyRouter = jasmine.createSpyObj('Router', ['navigate']);

    await TestBed.configureTestingModule({
      declarations: [GameComponent],
      providers: [
        { provide: FormGameService, useValue: spyService },
        { provide: Router, useValue: spyRouter }
      ],
      schemas: [NO_ERRORS_SCHEMA]
    }).compileComponents();

    fixture = TestBed.createComponent(GameComponent);
    component = fixture.componentInstance;
    formGameServiceSpy = TestBed.inject(FormGameService) as jasmine.SpyObj<FormGameService>;
    routerSpy = TestBed.inject(Router) as jasmine.SpyObj<Router>;
  });

  it('deve iniciar o timer e validar sessão no ngOnInit', fakeAsync(() => {
    fixture.detectChanges(); // ngOnInit

    expect(component.interval).toBeDefined();
    expect(formGameServiceSpy.finalizarSession).toHaveBeenCalled();

    // Testa se o tempo incrementa a cada segundo
    tick(1000);
    expect(component.tempo).toBe(1);
    tick(2000);
    expect(component.tempo).toBe(3);

    component.ngOnDestroy(); // Limpa o intervalo
  }));

  it('deve redirecionar para /main se a sessão não estiver ativa', () => {
    // Força o getter a retornar false
    Object.defineProperty(formGameServiceSpy, 'isSessionAtiva', { get: () => false });
    
    component.ngOnInit();
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/main']);
  });

  it('deve parar o timer e salvar dados ao vencer a partida', fakeAsync(() => {
    const mockRes = {
      resumo_partida: { pontuacao: 1000, gabarito: ['#FFF'] }
    };
    formGameServiceSpy.finalizarPartida.and.returnValue(of(mockRes));
    
    component.tempo = 45;
    component.venceu_partida(true);

    expect(formGameServiceSpy.setResultadoPartida).toHaveBeenCalledWith(true);
    expect(formGameServiceSpy.setTempoPartida).toHaveBeenCalledWith(45);
    expect(formGameServiceSpy.finalizarPartida).toHaveBeenCalled();
    
    tick(); // Resolve o subscribe
    expect(formGameServiceSpy.setPontuacao).toHaveBeenCalledWith(1000);
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/mastermind/resultados']);
  }));

  it('deve avançar rodadas e finalizar como derrota ao atingir o limite', () => {
    component.currentRound = 9; // Última rodada (0 a 9 = 10 rounds)
    component.totalRounds = 10;
    component.tempo = 120;

    component.advanceRound();

    expect(formGameServiceSpy.setResultadoPartida).toHaveBeenCalledWith(false);
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/mastermind/resultados']);
  });

  it('deve disparar o HostListener de confirmação de saída', () => {
    const event = new BeforeUnloadEvent();
    spyOn(event, 'preventDefault');
    
    component.confirmExit(event);
    
    expect(event.preventDefault).toHaveBeenCalled();
    expect(event.returnValue).toBeTrue();
  });

  it('deve limpar o intervalo ao destruir o componente', () => {
    component.iniciarTimer();
    const intervalId = component.interval;
    spyOn(window, 'clearInterval');

    component.ngOnDestroy();

    expect(window.clearInterval).toHaveBeenCalledWith(intervalId);
  });

  it('deve tratar erro crítico ao finalizar partida', () => {
    formGameServiceSpy.finalizarPartida.and.returnValue(throwError(() => new Error('Erro de rede')));
    spyOn(console, 'error');

    component.venceu_partida(true);

    expect(console.error).toHaveBeenCalledWith('Erro crítico ao finalizar partida:', jasmine.any(Error));
  });
});