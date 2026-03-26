// src/app/core/services/auth.service.spec.ts
import { TestBed } from '@angular/core/testing';
import { AuthService } from './auth';
import { HttpClientTestingModule, HttpTestingController } from '@angular/common/http/testing';
import { environment } from '../../../../../enviroments/dev';

describe('AuthService', () => {
  let service: AuthService;
  let httpMock: HttpTestingController;
  const mockToken = 'mock-token';
  const mockUserId = '12345';

  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [HttpClientTestingModule],
      providers: [AuthService],
    });
    service = TestBed.inject(AuthService);
    httpMock = TestBed.inject(HttpTestingController);

    // Limpar sessionStorage antes de cada teste
    sessionStorage.clear();
  });

  afterEach(() => {
    httpMock.verify(); // Garantir que não haja requisições pendentes
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });

  // ====================
  // --- TOKEN TESTS ---
  // ====================
  it('should set and get token', () => {
    service.setToken(mockToken);
    expect(service.getToken()).toBe(mockToken);
  });

  it('should detect if token exists', () => {
    expect(service['hasToken']()).toBe(false); // sem token
    service.setToken(mockToken);
    expect(service['hasToken']()).toBe(true);
  });

  // ===========================
  // --- LOGIN STATUS TESTS ---
  // ===========================
  it('should emit login status', (done) => {
    service.isLoggedIn$().subscribe((status: any) => {
      expect(status).toBe(false); // sem token inicialmente
      done();
    });
  });

  it('should update login status after setting token', (done) => {
    service.isLoggedIn$().subscribe((status: any) => {
      // Não passa direto porque o observable emite assim que chamado
      if (status) {
        expect(status).toBe(true);
        done();
      }
    });
    service.setToken(mockToken);
  });

  it('should update login status after logout', (done) => {
    service.setToken(mockToken);
    service.isLoggedIn$().subscribe((status: any) => {
      if (!status) {
        expect(status).toBe(false);
        done();
      }
    });
    service.logout();
  });

  // ===========================
  // --- USER ID TESTS ---
  // ===========================
  it('should set and get user id', () => {
    service.setUserId(mockUserId);
    expect(service.getUserId()).toBe(mockUserId);
  });

  it('should clear user id', () => {
    service.setUserId(mockUserId);
    service.clearUserId();
    expect(service.getUserId()).toBeNull();
  });

  it('should clear user id on logout', () => {
    service.setUserId(mockUserId);
    service.setToken(mockToken);
    service.logout();
    expect(service.getUserId()).toBeNull();
    expect(service.getToken()).toBeNull();
  });

  // ===========================
  // --- API CALLS TESTS ---
  // ===========================
  it('should call register API', () => {
    const formData = new FormData();
    formData.append('username', 'jorge');

    service.register(formData).subscribe();

    const req = httpMock.expectOne(`${environment.apiUrl}/cadastrar`);
    expect(req.request.method).toBe('POST');
    req.flush({}); // simular resposta
  });

  it('should call login API', () => {
    const data = { username: 'jorge', senha: '1234' };
    service.login(data).subscribe();

    const req = httpMock.expectOne(`${environment.apiUrl}/login`);
    expect(req.request.method).toBe('POST');
    req.flush({ token: mockToken });
  });
});