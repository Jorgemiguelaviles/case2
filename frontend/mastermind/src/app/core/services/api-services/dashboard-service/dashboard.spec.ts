import { TestBed } from '@angular/core/testing';
import { HttpClientTestingModule, HttpTestingController } from '@angular/common/http/testing';
import { DashboardService } from './dashboard-service'; // Verifique se o nome do arquivo está com hífen ou underline
import { environment } from '../../../../../enviroments/dev';
import { DashboardRequestPayload } from '../../../interfaces/DTO/DashboardRequestPayload';
import { HttpErrorResponse } from '@angular/common/http';

describe('DashboardService', () => {
  let service: DashboardService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [HttpClientTestingModule],
      providers: [DashboardService]
    });

    service = TestBed.inject(DashboardService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => {
    // Garante que nenhuma requisição ficou "pendurada"
    httpMock.verify();
  });

  it('deve ser criado (Smoke Test)', () => {
    expect(service).toBeTruthy();
  });

  it('deve chamar buscarRelatorios via POST e retornar os dados corretamente', () => {
    // 1. Payload seguindo a estrutura real do seu projeto
    const payload: DashboardRequestPayload = { 
      id_user: '123', 
      tipo_filtro: 'meu',
      categoria: 'partidas',
      data_inicio: '2026-01-01',
      data_fim: '2026-03-25'
    };

    // 2. Mock da resposta (baseado no que o seu Python envia)
    const mockResponse = { 
      status: 'success', 
      response: { 
        barras: { data: [10, 20], labels: ['Fácil', 'Médio'], max_valor: 30 } 
      } 
    };

    service.buscarRelatorios(payload).subscribe((res: any) => {
      expect(res).toEqual(mockResponse);
    });

    // 3. Validação da requisição HTTP
    const req = httpMock.expectOne(`${environment.apiUrl}/relatorios/partidas`);
    
    expect(req.request.method).toBe('POST');
    expect(req.request.body).toEqual(payload);
    expect(req.request.headers.get('Content-Type')).toBe('application/json');

    // 4. Libera a resposta mockada
    req.flush(mockResponse);
  });

  it('deve tratar erros de servidor (500) corretamente', (done) => {
    const payload: DashboardRequestPayload = { tipo_filtro: 'todos', categoria: 'partidas' };

    service.buscarRelatorios(payload).subscribe({
      next: () => {
        fail('A requisição deveria ter falhado com erro 500');
        done();
      },
      error: (error: HttpErrorResponse) => {
        expect(error.status).toBe(500);
        expect(error.statusText).toBe('Server Error');
        done(); // Usamos o done() para garantir que o teste esperou o erro assíncrono
      }
    });

    const req = httpMock.expectOne(`${environment.apiUrl}/relatorios/partidas`);
    
    // Simula o erro vindo do backend
    req.flush('Erro no servidor', { status: 500, statusText: 'Server Error' });
  });
});