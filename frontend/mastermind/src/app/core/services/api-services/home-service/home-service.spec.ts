import { TestBed } from '@angular/core/testing';
import { HttpClientTestingModule, HttpTestingController } from '@angular/common/http/testing';
import { HomeService } from './home.service';
import { environment } from '../../../../../enviroments/dev';

describe('HomeService', () => {
  let service: HomeService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [HttpClientTestingModule],
      providers: [HomeService]
    });

    service = TestBed.inject(HomeService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => {
    // Garante que não houve requisições não respondidas
    httpMock.verify();
  });

  it('deve ser criado', () => {
    expect(service).toBeTruthy();
  });

  it('deve enviar o id_user como parâmetro na URL quando fornecido', () => {
    const mockId = 'user-123';
    const mockResponse = { nome: 'Jorge', cargo: 'Dev' };

    service.verifica_dados_usuario(mockId).subscribe(res => {
      expect(res).toEqual(mockResponse);
    });

    // O HttpTestingController verifica a URL completa com os Params
    const req = httpMock.expectOne(req => 
      req.url === `${environment.apiUrl}/dados_basicos_usuario` && 
      req.params.get('id') === mockId
    );

    expect(req.request.method).toBe('GET');
    req.flush(mockResponse);
  });

  it('deve enviar a requisição sem o parâmetro "id" quando id_user for null', () => {
    service.verifica_dados_usuario(null).subscribe();

    const req = httpMock.expectOne(req => 
      req.url === `${environment.apiUrl}/dados_basicos_usuario`
    );

    expect(req.request.params.has('id')).toBeFalse();
    expect(req.request.method).toBe('GET');
    req.flush({});
  });

  it('deve lidar com erro 404 caso o usuário não seja encontrado', () => {
    service.verifica_dados_usuario('id-inexistente').subscribe({
      next: () => fail('Deveria ter falhado'),
      error: (error) => {
        expect(error.status).toBe(404);
      }
    });

    const req = httpMock.expectOne(req => req.url.includes('/dados_basicos_usuario'));
    req.flush('Usuário não encontrado', { status: 404, statusText: 'Not Found' });
  });
});