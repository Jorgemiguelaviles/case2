import { TestBed } from '@angular/core/testing';
import { HttpClientTestingModule, HttpTestingController } from '@angular/common/http/testing';
import { HTTP_INTERCEPTORS, HttpClient, HttpErrorResponse } from '@angular/common/http';
import { Router } from '@angular/router';
import { AuthInterceptor } from './auth-interceptor'; // Ajuste o caminho

describe('AuthInterceptor', () => {
  let httpMock: HttpTestingController;
  let httpClient: HttpClient;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(() => {
    routerSpy = jasmine.createSpyObj('Router', ['navigate']);

    TestBed.configureTestingModule({
      imports: [HttpClientTestingModule],
      providers: [
        AuthInterceptor,
        { provide: Router, useValue: routerSpy },
        {
          provide: HTTP_INTERCEPTORS,
          useClass: AuthInterceptor,
          multi: true,
        },
      ],
    });

    httpMock = TestBed.inject(HttpTestingController);
    httpClient = TestBed.inject(HttpClient);
    sessionStorage.clear(); // Garante ambiente limpo antes de cada teste
  });

  afterEach(() => {
    httpMock.verify(); // Garante que não há requisições pendentes
  });

  it('deve adicionar o cabeçalho Authorization quando houver um token no sessionStorage', () => {
    const mockToken = 'meu-token-123';
    sessionStorage.setItem('token', mockToken);

    httpClient.get('/test').subscribe();

    const httpRequest = httpMock.expectOne('/test');

    expect(httpRequest.request.headers.has('Authorization')).toBeTrue();
    expect(httpRequest.request.headers.get('Authorization')).toBe(`Bearer ${mockToken}`);
  });

  it('NÃO deve adicionar o cabeçalho Authorization quando o token não existir', () => {
    httpClient.get('/test').subscribe();

    const httpRequest = httpMock.expectOne('/test');

    expect(httpRequest.request.headers.has('Authorization')).toBeFalse();
  });

  it('deve limpar sessionStorage e navegar para /login em caso de erro 401', () => {
    sessionStorage.setItem('token', 'token-expirado');
    spyOn(sessionStorage, 'clear').and.callThrough(); // Monitora o clear

    httpClient.get('/test').subscribe({
      next: () => fail('Deveria ter falhado com erro 401'),
      error: (error: HttpErrorResponse) => {
        expect(error.status).toBe(401);
      }
    });

    const httpRequest = httpMock.expectOne('/test');

    // Simula a resposta 401 vinda do servidor
    httpRequest.flush('Unauthorized', { status: 401, statusText: 'Unauthorized' });

    expect(sessionStorage.clear).toHaveBeenCalled();
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/login']);
  });

  it('deve apenas repassar o erro quando o status NÃO for 401', () => {
    httpClient.get('/test').subscribe({
      next: () => fail('Deveria ter falhado com erro 500'),
      error: (error: HttpErrorResponse) => {
        expect(error.status).toBe(500);
      }
    });

    const httpRequest = httpMock.expectOne('/test');
    httpRequest.flush('Erro de Servidor', { status: 500, statusText: 'Server Error' });

    expect(routerSpy.navigate).not.toHaveBeenCalled();
  });
});