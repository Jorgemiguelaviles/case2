import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { ReactiveFormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { CadastroComponent } from './cadastro.component';
import { AuthService } from '../../../../core/services/api-services/auth-service/auth';
import { of, throwError } from 'rxjs';
import { NO_ERRORS_SCHEMA } from '@angular/core';

describe('CadastroComponent', () => {
  let component: CadastroComponent;
  let fixture: ComponentFixture<CadastroComponent>;
  let authServiceSpy: jasmine.SpyObj<AuthService>;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(async () => {
    authServiceSpy = jasmine.createSpyObj('AuthService', ['register', 'setUserId', 'setToken']);
    routerSpy = jasmine.createSpyObj('Router', ['navigate']);

    await TestBed.configureTestingModule({
      declarations: [CadastroComponent],
      imports: [ReactiveFormsModule],
      providers: [
        { provide: AuthService, useValue: authServiceSpy },
        { provide: Router, useValue: routerSpy }
      ],
      schemas: [NO_ERRORS_SCHEMA]
    }).compileComponents();

    fixture = TestBed.createComponent(CadastroComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve iniciar com o formulário inválido', () => {
    expect(component.form.valid).toBeFalse();
  });

  it('deve emitir o evento "voltar" ao chamar voltarLogin', () => {
    spyOn(component.voltar, 'emit');
    component.voltarLogin();
    expect(component.voltar.emit).toHaveBeenCalled();
  });

  it('deve processar a seleção de arquivo de avatar', (done) => {
    const blob = new Blob([''], { type: 'image/png' });
    const file = new File([blob], 'avatar.png');
    const event = { target: { files: [file] } };

    component.onFileSelected(event);

    expect(component.form.get('avatar')?.value).toBe(file);
    
    // O FileReader é assíncrono, aguardamos um pouco para o preview
    setTimeout(() => {
      expect(component.preview).toBeTruthy();
      done();
    }, 100);
  });

  it('deve realizar o cadastro com sucesso e navegar após 5 segundos', fakeAsync(() => {
    // 1. Preenche o form
    component.form.patchValue({
      username: 'jorgeTech',
      email: 'jorge@itau.com',
      senha: 'SenhaForte123!',
      avatar: new File([], 'img.png')
    });

    const mockResponse = {
      response: {
        id_usuario: 'user-uuid',
        token: 'token-fake-123',
        message: 'Sucesso!'
      }
    };

    authServiceSpy.register.and.returnValue(of(mockResponse));

    // 2. Chama o método
    component.criarConta();

    // 3. Verificações imediatas
    expect(authServiceSpy.register).toHaveBeenCalled();
    expect(authServiceSpy.setUserId).toHaveBeenCalledWith('user-uuid');
    expect(authServiceSpy.setToken).toHaveBeenCalledWith('token-fake-123');
    expect(component.successMessage).toBe('Sucesso!');

    // 4. Simula a passagem de 5 segundos para o redirecionamento
    tick(5000);
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/main']);
  }));

  it('deve tratar erro de validação (Array de erros do Pydantic/FastAPI)', () => {
    const errorResponse = {
      error: {
        detail: [{ msg: 'Email já cadastrado' }]
      }
    };
    
    authServiceSpy.register.and.returnValue(throwError(() => errorResponse));
    
    // Força o form a ser válido para passar pela guarda inicial
    spyOnProperty(component.form, 'invalid').and.returnValue(false);
    
    component.criarConta();

    expect(component.errorMessage).toBe('Email já cadastrado');
  });

  it('deve limpar a mensagem de erro quando o usuário altera o formulário', () => {
    component.errorMessage = 'Erro antigo';
    component.form.get('username')?.setValue('Novo Nome');
    
    expect(component.errorMessage).toBe('');
  });
});