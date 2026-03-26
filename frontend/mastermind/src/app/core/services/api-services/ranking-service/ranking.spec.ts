import { TestBed } from '@angular/core/testing';
import { HttpClientTestingModule, HttpTestingController } from '@angular/common/http/testing';
import { RankingService } from './ranking.service';
import { environment } from '../../../../../enviroments/dev';

describe('RankingService', () => {
  let service: RankingService;
  let httpMock: HttpTestingController;

  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [HttpClientTestingModule],
      providers: [RankingService]
    });

    service = TestBed.inject(RankingService);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => {
    // Verifica se não há requisições abertas após cada teste
    httpMock.verify();
  });

  it('deve ser criado (Smoke Test)', () => {
    expect(service).toBeTruthy();
  });

  it('deve chamar o endpoint recupera_ranking via GET e retornar a lista de jogadores', () => {
    // 1. Mock da resposta do Ranking (Exatamente como o seu Backend envia)
    const mockRankingResponse = {
      status: 'success',
      response: {
        ranking: [
          { rank: 1, nome: 'Jorge', pontos: 1000, melhorTempo: '01:30', avatar: 'base64...' },
          { rank: 2, nome: 'Visitante', pontos: 850, melhorTempo: '02:15', avatar: '' }
        ]
      }
    };

    // 2. Faz a chamada ao serviço
    service.verifica_ranking().subscribe((res) => {
      expect(res.status).toBe('success');
      expect(res.response.ranking.length).toBe(2);
      expect(res.response.ranking[0].nome).toBe('Jorge');
    });

    // 3. Valida a requisição HTTP
    const req = httpMock.expectOne(`${environment.apiUrl}/recupera_ranking`);
    
    expect(req.request.method).toBe('GET');
    
    // 4. Responde a requisição com os dados mockados
    req.flush(mockRankingResponse);
  });

  it('deve tratar erro 500 ao tentar recuperar o ranking', () => {
    service.verifica_ranking().subscribe({
      next: () => fail('A requisição deveria ter falhado'),
      error: (error) => {
        expect(error.status).toBe(500);
      }
    });

    const req = httpMock.expectOne(`${environment.apiUrl}/recupera_ranking`);
    
    // Simula falha no banco de dados ou erro interno do Python
    req.flush('Erro ao carregar ranking', { status: 500, statusText: 'Internal Server Error' });
  });
});