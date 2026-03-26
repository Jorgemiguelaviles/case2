import { ComponentFixture, TestBed } from '@angular/core/testing';
import { SelecionaDificuldadeComponent } from './seleciona-dificuldade.component';
import { Router } from '@angular/router';
import { FormGameService } from '../../../../core/services/form-game/form-game.service';
import { AuthService } from '../../../../core/services/api-services/auth-service/auth';
import { GameService } from '../../../../core/services/api-services/game-service/game-service';
import { FormBuilder, ReactiveFormsModule } from '@angular/forms';
import { of, throwError } from 'rxjs';
import { NO_ERRORS_SCHEMA } from '@angular/core';

describe('SelecionaDificuldadeComponent', () => {
  let component: SelecionaDificuldadeComponent;
  let fixture: ComponentFixture<SelecionaDificuldadeComponent>;
  
  // Spies
  let routerSpy: jasmine.SpyObj<Router>;
  let formGameServiceSpy: jasmine.SpyObj<FormGameService>;
  let authServiceSpy: jasmine.SpyObj<AuthService>;
  let gameServiceSpy: jasmine.SpyObj<GameService>;

  beforeEach(async () => {
    routerSpy = jasmine.createSpyObj('Router', ['navigate']);
    formGameServiceSpy = jasmine.createSpyObj('FormGameService', [
      'getForm', 'setListaCores', 'setNGaps', 'setIdPartida', 'ativarSession'
    ]);
    authServiceSpy = jasmine.createSpyObj('AuthService', ['getUserId']);
    gameServiceSpy = jasmine.createSpyObj('GameService', ['createNovoJogo']);

    // Mock do formulário interno
    const fb = new FormBuilder();
    const mockForm = fb.group({ dificuldade: [null] });
    formGameServiceSpy.getForm.and.returnValue(mockForm);

    await TestBed.configureTestingModule({
      declarations: [SelecionaDificuldadeComponent],
      imports: [ReactiveFormsModule],
      providers: [
        { provide: Router, useValue: routerSpy },
        { provide: FormGameService, useValue: formGameServiceSpy },
        { provide: AuthService, useValue: authServiceSpy },
        { provide: GameService, useValue: gameServiceSpy }
      ],
      schemas: [NO_ERRORS_SCHEMA]
    }).compileComponents();

    fixture = TestBed.createComponent(SelecionaDificuldadeComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve inicializar com dificuldade nula e carregar o form', () => {
    expect(component.form).toBeDefined();
    expect(component.dificuldadeSelecionada).toBeNull();
    expect(formGameServiceSpy.getForm).toHaveBeenCalled();
  });

  it('deve atualizar a dificuldade e a configuração ao chamar setDificuldade', () => {
    component.setDificuldade('medio');
    
    expect(component.dificuldadeSelecionada).toBe('medio');
    expect(component.configSelecionada).toEqual({ slots: 4, cores: 6 });
    expect(component.form.get('dificuldade')?.value).toBe('medio');
  });

  it('deve iniciar um novo jogo com sucesso e salvar as configs no service', () => {
    // 1. Setup do estado
    authServiceSpy.getUserId.and.returnValue('uuid-jorge-123');
    component.setDificuldade('facil');

    const mockResponse = {
      lista_cores: ['#FF0000', '#00FF00'],
      n_de_espacos: '3',
      id_partida: 'partida-xyz'
    };
    gameServiceSpy.createNovoJogo.and.returnValue(of(mockResponse));

    // 2. Execução
    component.novoJogo();

    // 3. Validações
    expect(gameServiceSpy.createNovoJogo).toHaveBeenCalledWith({
      id_usuario: 'uuid-jorge-123',
      dificuldade: 'facil'
    });
    expect(formGameServiceSpy.setListaCores).toHaveBeenCalledWith(['#FF0000', '#00FF00']);
    expect(formGameServiceSpy.setNGaps).toHaveBeenCalledWith('3');
    expect(formGameServiceSpy.setIdPartida).toHaveBeenCalledWith('partida-xyz');
    expect(formGameServiceSpy.ativarSession).toHaveBeenCalled();
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/mastermind/jogo']);
  });

  it('não deve chamar a API se o id_usuario ou dificuldade estiverem ausentes', () => {
    authServiceSpy.getUserId.and.returnValue(null);
    spyOn(console, 'error');

    component.novoJogo();

    expect(gameServiceSpy.createNovoJogo).not.toHaveBeenCalled();
    expect(console.error).toHaveBeenCalled();
  });

  it('deve tratar erro na criação do jogo pela API', () => {
    authServiceSpy.getUserId.and.returnValue('123');
    component.setDificuldade('medio');
    gameServiceSpy.createNovoJogo.and.returnValue(throwError(() => new Error('422 Unprocessable Entity')));
    spyOn(console, 'error');

    component.novoJogo();

    expect(console.error).toHaveBeenCalledWith('Falha ao iniciar nova partida:', jasmine.any(Error));
  });

  it('deve disparar o HostListener de confirmação de saída ao recarregar a página', () => {
    const event = new BeforeUnloadEvent();
    spyOn(event, 'preventDefault');
    
    component.confirmExit(event);
    
    expect(event.preventDefault).toHaveBeenCalled();
    expect(event.returnValue).toBeTrue();
  });
});