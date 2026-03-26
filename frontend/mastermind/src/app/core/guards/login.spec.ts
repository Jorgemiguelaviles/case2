import { TestBed } from '@angular/core/testing';
import { Router } from '@angular/router';
import { authGuard } from './login.guard'; // Ajuste o caminho conforme sua pasta
import { AuthService } from '../services/api-services/auth-service/auth';
import { of } from 'rxjs';
import { ActivatedRouteSnapshot, RouterStateSnapshot } from '@angular/router';

describe('authGuard', () => {
  let authServiceSpy: jasmine.SpyObj<AuthService>;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(() => {
    // Criamos Mocks (Spies) para não depender das classes reais
    authServiceSpy = jasmine.createSpyObj('AuthService', ['isLoggedIn$']);
    routerSpy = jasmine.createSpyObj('Router', ['navigate']);

    TestBed.configureTestingModule({
      providers: [
        { provide: AuthService, useValue: authServiceSpy },
        { provide: Router, useValue: routerSpy }
      ]
    });
  });

  // Função auxiliar para rodar o Guard no contexto de injeção do Angular
  const executeGuard = (route: ActivatedRouteSnapshot, state: RouterStateSnapshot) => 
    TestBed.runInInjectionContext(() => authGuard(route, state));

  it('deve permitir o acesso (true) quando o usuário estiver logado', (done) => {
    // Simula que o serviço retorna TRUE (Logado)
    authServiceSpy.isLoggedIn$.and.returnValue(of(true));

    const result = executeGuard({} as any, {} as any);

    if (result instanceof Array || result instanceof Object) {
      (result as any).subscribe((res: boolean) => {
        expect(res).toBeTrue();
        expect(routerSpy.navigate).not.toHaveBeenCalled();
        done();
      });
    }
  });

  it('deve negar o acesso (false) e redirecionar para /login quando não estiver logado', (done) => {
    // Simula que o serviço retorna FALSE (Deslogado)
    authServiceSpy.isLoggedIn$.and.returnValue(of(false));

    const result = executeGuard({} as any, {} as any);

    if (result instanceof Array || result instanceof Object) {
      (result as any).subscribe((res: boolean) => {
        expect(res).toBeFalse();
        expect(routerSpy.navigate).toHaveBeenCalledWith(['/login']);
        done();
      });
    }
  });
});