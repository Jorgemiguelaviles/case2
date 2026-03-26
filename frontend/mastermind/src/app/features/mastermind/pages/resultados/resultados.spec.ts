import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Router } from '@angular/router';
import { ResultadosComponent } from './resultados.component';
import { FormGameService } from '../../../../core/services/form-game/form-game.service';
import { RouterTestingModule } from '@angular/router/testing';

describe('ResultadosComponent', () => {
  let component: ResultadosComponent;
  let fixture: ComponentFixture<ResultadosComponent>;
  let formGameServiceSpy: jasmine.SpyObj<FormGameService>;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(async () => {
    const spyService = jasmine.createSpyObj('FormGameService', [
      'finalizarSession', 
      'getDificuldade', 
      'getResultadoPartida', 
      'getTempoPartida', 
      'getGabarito', 
      'getPontuacao'
    ], {
      isSessionAtiva: true // Simula sessão ativa por padrão
    });

    const spyRouter = jasmine.createSpyObj('Router', ['navigate']);

    await TestBed.configureTestingModule({
      declarations: [ResultadosComponent],
      imports: [RouterTestingModule],
      providers: [
        { provide: FormGameService, useValue: spyService },
        { provide: Router, useValue: spyRouter }
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(ResultadosComponent);
    component = fixture.componentInstance;
    formGameServiceSpy = TestBed.inject(FormGameService) as jasmine.SpyObj<FormGameService>;
    routerSpy = TestBed.inject(Router) as jasmine.SpyObj<Router>;
  });

  it('deve carregar todos os dados da partida com sucesso no ngOnInit', () => {
    // Configuramos os retornos do mock
    formGameServiceSpy.getDificuldade.and.returnValue('Difícil');
    formGameServiceSpy.getResultadoPartida.and.returnValue(true);
    formGameServiceSpy.getTempoPartida.and.returnValue('01:30');
    formGameServiceSpy.getGabarito.and.returnValue(['#FF0000', '#00FF00']);
    formGameServiceSpy.getPontuacao.and.returnValue('1500');

    fixture.detectChanges(); // Aciona ngOnInit

    expect(component.dificuldade).toBe('Difícil');
    expect(component.venceu).toBeTrue();
    expect(component.tempo).toBe('01:30');
    expect(component.gabarito).toEqual(['#FF0000', '#00FF00']);
    expect(component.pontuacao).toBe(1500);
    expect(formGameServiceSpy.finalizarSession).toHaveBeenCalled();
  });

  it('deve redirecionar para /main se a sessão NÃO estiver ativa', () => {
    // Força a sessão como inativa usando Object.defineProperty (por ser getter)
    Object.defineProperty(formGameServiceSpy, 'isSessionAtiva', { get: () => false });

    component.ngOnInit();

    expect(routerSpy.navigate).toHaveBeenCalledWith(['/main']);
    // Garante que não tentou carregar os outros dados
    expect(formGameServiceSpy.getDificuldade).not.toHaveBeenCalled();
  });

  it('deve navegar para /main ao clicar em voltarInicio', () => {
    component.voltarInicio();
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/main']);
  });
});