import { inject } from '@angular/core';
import { CanActivateFn, Router } from '@angular/router';
import { AuthService } from '../services/api-services/auth-service/auth';
import { map, take, delay } from 'rxjs/operators';

export const authGuard: CanActivateFn = (route, state) => {
  const authService = inject(AuthService);
  const router = inject(Router);

  // Usamos pipe para garantir que o valor atual seja processado
  return authService.isLoggedIn$().pipe(
    take(1), // Pega o valor atual e encerra a observação
    map(isLogged => {
      if (isLogged) {
        return true;
      }

      console.warn('Acesso negado via Guard');
      router.navigate(['/login']);
      return false;
    })
  );
};