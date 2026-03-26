import { Injectable } from '@angular/core';
import { HttpInterceptor, HttpRequest, HttpHandler, HttpEvent, HttpErrorResponse } from '@angular/common/http';
import { Observable, throwError } from 'rxjs';
import { catchError } from 'rxjs/operators';
import { Router } from '@angular/router';

@Injectable()
export class AuthInterceptor implements HttpInterceptor {

  constructor(private router: Router) {}

  intercept(req: HttpRequest<any>, next: HttpHandler): Observable<HttpEvent<any>> {
    const token = sessionStorage.getItem("token");

    let request = req;

    // 1. Clona a requisição para adicionar o Bearer Token
    if (token) {
      request = req.clone({
        setHeaders: {
          Authorization: `Bearer ${token}`
        }
      });
    }

    // 2. Executa a requisição e "escuta" por erros (401 especificamente)
    return next.handle(request).pipe(
      
      catchError((error: HttpErrorResponse) => {

        
        // Se o backend (seu Middleware) retornar 401 (Unauthorized)
        if (error.status === 401) {
          console.warn("Sessão inválida ou expirada. Redirecionando...");
          
          // Limpa os dados para segurança
          sessionStorage.clear();
          
          // Redireciona para o login
          this.router.navigate(['/login']);
        }

        // Repassa o erro para o componente que fez a chamada tratar (ex: mostrar o toast de erro)
        return throwError(() => error);
      })
    );
  }
}