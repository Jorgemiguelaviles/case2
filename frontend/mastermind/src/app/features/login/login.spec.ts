import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { LoginComponent } from './login.component';
import { AuthService } from '../../core/services/api-services/auth-service/auth';
import { Router } from '@angular/router';
import { of, throwError } from 'rxjs';
import { FormsModule } from '@angular/forms';
import { NO_ERRORS_SCHEMA } from '@angular/core';

describe('LoginComponent', () => {
  let component: LoginComponent;
  let fixture: ComponentFixture<LoginComponent>;
  let authServiceSpy: jasmine.SpyObj<AuthService>;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(async () => {
    authServiceSpy = jasmine.createSpyObj('AuthService', ['login', 'register', 'setToken', 'setUserId']);
    routerSpy = jasmine.createSpyObj('Router', ['navigate']);

    await TestBed.configureTestingModule({
      declarations: [LoginComponent],
      imports: [FormsModule],
      providers: [
        { provide: AuthService, useValue: authServiceSpy },
        { provide: Router, useValue: routerSpy }
      ],
      schemas: [NO_ERRORS_SCHEMA]
    }).compileComponents();

    fixture = TestBed.createComponent(LoginComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve iniciar na fase "intro"', () => {
    expect(component.fase).toBe('intro');
  });

  it('deve disparar a sequência de animação ao clicar ou pressionar tecla (iniciar)', fakeAsync(() => {
    // Simula o HostListener
    component.iniciar();
    
    expect(component.piscando).toBeTrue();
    
    tick(1000);
    expect(component.esconderTexto).toBeTrue();
    
    tick(3000); // Avança o restante dos timeouts (1300ms e 2200ms)
    expect(component.animouTitulo).toBeTrue();
    expect(component.fase).toBe('login');
  }));

  it('deve realizar login com sucesso e persistir dados', () => {
    const mockRes = {
      response: {
        token: 'token-123',
        user: { id_user: 'user-abc' }
      }
    };
    authServiceSpy.login.and.returnValue(of(mockRes));

    component.loginData = { username: 'jorge', senha: '123' };
    component.onLogin();

    expect(authServiceSpy.setToken).toHaveBeenCalledWith('token-123');
    expect(authServiceSpy.setUserId).toHaveBeenCalledWith('user-abc');
    expect(component.isLoading).toBeFalse();
  });

  it('deve realizar cadastro com FormData e trocar de tela', () => {
    authServiceSpy.register.and.returnValue(of({}));
    spyOn(window, 'alert');

    component.cadastroData = { nome: 'Jorge', email: 'j@j.com', senha: '123' };
    component.avatarSelecionado = new File([], 'avatar.png');
    
    component.onCadastro();

    expect(authServiceSpy.register).toHaveBeenCalled();
    expect(window.alert).toHaveBeenCalledWith('Cadastro realizado com sucesso!');
  });

  it('deve tratar erro na chamada de API', () => {
    const errorRes = { error: { detail: 'Usuário não encontrado' } };
    authServiceSpy.login.and.returnValue(throwError(() => errorRes));

    component.onLogin();

    expect(component.errorMessage).toBe('Usuário não encontrado');
    expect(component.isLoading).toBeFalse();
  });

  it('deve trocar de tela com efeito de animação', fakeAsync(() => {
    component.trocarTela('cadastro');
    
    expect(component.animando).toBeTrue();
    
    tick(400);
    expect(component.tela).toBe('cadastro');
    expect(component.animando).toBeFalse();
  }));

  it('deve capturar o arquivo selecionado no input file', () => {
    const mockFile = new File([], 'test.png');
    const mockEvent = { target: { files: [mockFile] } };
    
    component.onFileSelected(mockEvent);
    
    expect(component.avatarSelecionado).toBe(mockFile);
  });
});