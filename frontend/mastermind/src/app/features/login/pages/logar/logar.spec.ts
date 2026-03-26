import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { ReactiveFormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { LogarComponent } from './logar.component';
import { AuthService } from '../../../../core/services/api-services/auth-service/auth';
import { of, throwError } from 'rxjs';
import { NO_ERRORS_SCHEMA } from '@angular/core';

describe('LogarComponent', () => {
  let component: LogarComponent;
  let fixture: ComponentFixture<LogarComponent>;
  let authServiceSpy: jasmine.SpyObj<AuthService>;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(async () => {
    // Criamos os mocks das dependências
    authServiceSpy = jasmine.createSpyObj('AuthService', ['login', 'setUserId', 'setToken']);
    routerSpy = jasmine.createSpyObj('Router', ['navigate']);
    
    // Configuramos o retorno do navigate para simular sucesso na promessa
    routerSpy.navigate.and.returnValue(Promise.resolve(true));

    await TestBed.configureTestingModule({
      declarations: [LogarComponent],
      imports: [ReactiveFormsModule],
      providers: [
        { provide: AuthService, useValue: authServiceSpy },
        { provide: Router, useValue: routerSpy }
      ],
      schemas: [NO_ERRORS_SCHEMA]
    }).compileComponents();

    fixture = TestBed.createComponent(LogarComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve iniciar com o formulário de login inválido', () => {
    expect(component.form.valid).toBeFalse();
  });

  it('deve emitir o evento de cadastro ao chamar abrirCadastro', () => {
    spyOn(component.Cadastro, 'emit');
    component.abrirCadastro();
    expect(component.Cadastro.emit).toHaveBeenCalled();
  });

  it('deve realizar login com sucesso, persistir dados e navegar após 1 segundo', fakeAsync(() => {
    // 1. Preenche o formulário
    component.form.patchValue({ usuario: 'jorgeAdmin', senha: '123' });

    // 2. Mock da resposta do servidor (testando os dois caminhos de extração de dados)
    const mockResponse = {
      response: {
        user: { id_usuario: 'uuid-jorge-123' },
        token: 'jwt-token-valido'
      },
      message: 'Bem-vindo ao jorgeTech!'
    };

    authServiceSpy.login.and.returnValue(of(mockResponse));

    // 3. Executa o login
    component.logar();

    // 4. Validações de persistência
    expect(authServiceSpy.setUserId).toHaveBeenCalledWith('uuid-jorge-123');
    expect(authServiceSpy.setToken).toHaveBeenCalledWith('jwt-token-valido');
    expect(component.successMessage).toBe('Bem-vindo ao jorgeTech!');
    expect(component.saindo).toBeTrue(); // Ativa a animação de saída

    // 5. Simula o delay de 1000ms da animação
    tick(1000);
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/main']);
  }));

  it('deve extrair userId e token mesmo que venham na raiz do objeto (fallback)', fakeAsync(() => {
    component.form.patchValue({ usuario: 'jorge', senha: '123' });
    
    // Resposta alternativa sem o nó "response"
    const mockResponseFlat = {
      id_usuario: 'uuid-flat',
      token: 'token-flat'
    };

    authServiceSpy.login.and.returnValue(of(mockResponseFlat));
    component.logar();

    expect(authServiceSpy.setUserId).toHaveBeenCalledWith('uuid-flat');
    expect(authServiceSpy.setToken).toHaveBeenCalledWith('token-flat');
    
    tick(1000);
  }));

  it('deve exibir mensagem de erro quando as credenciais forem inválidas', () => {
    const errorResponse = {
      error: { detail: 'Usuário ou senha incorretos' }
    };

    authServiceSpy.login.and.returnValue(throwError(() => errorResponse));
    
    component.form.patchValue({ usuario: 'errado', senha: '000' });
    component.logar();

    expect(component.errorMessage).toBe('Usuário ou senha incorretos');
    expect(component.successMessage).toBeNull();
  });

  it('deve usar mensagem genérica de erro se o backend não enviar detalhe', () => {
    authServiceSpy.login.and.returnValue(throwError(() => new Error('Erro 500')));
    
    component.form.patchValue({ usuario: 'jorge', senha: '123' });
    component.logar();

    expect(component.errorMessage).toBe('Credenciais inválidas ou falha no servidor.');
  });
});