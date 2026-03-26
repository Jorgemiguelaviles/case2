import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { BehaviorSubject, Observable } from 'rxjs';
import { environment } from '../../../../../enviroments/dev';

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  private baseUrl = environment.apiUrl;
  private id_user: string | null = null;

  // 1. Criamos o "rastreador" de login (inicia checando se já existe token)
  private loggedIn = new BehaviorSubject<boolean>(this.hasToken());

  constructor(private http: HttpClient) {}

  // --- MÉTODOS DE API ---
  register(formData: FormData): Observable<any> {
    return this.http.post(`${this.baseUrl}/cadastrar`, formData);
  }

  login(data: { username: string; senha: string }): Observable<any> {
    return this.http.post(`${this.baseUrl}/login`, data);
  }

  // --- GESTÃO DE TOKEN (Padronizado para sessionStorage) ---
  setToken(token: string): void {
    sessionStorage.setItem('token', token);
    this.updateLoginStatus(); // Avisa o sistema que logou
  }

  getToken(): string | null {
    return sessionStorage.getItem('token');
  }

  private hasToken(): boolean {
    return !!this.getToken();
  }

  // --- REATIVIDADE PARA O GUARD ---
  // O Guard vai assinar esse método
  isLoggedIn$(): Observable<boolean> {
    return this.loggedIn.asObservable();
  }

  updateLoginStatus(): void {
    this.loggedIn.next(this.hasToken());
  }

  // --- GESTÃO DE USUÁRIO E LOGOUT ---
  logout(): void {
    sessionStorage.removeItem('token');
    sessionStorage.removeItem('user_id');
    this.id_user = null;
    this.updateLoginStatus(); // Avisa o sistema que deslogou
  }

  setUserId(id: string): void {
    this.id_user = id;
    sessionStorage.setItem('user_id', id);
  }

  getUserId(): string | null {
    if (!this.id_user) {
      this.id_user = sessionStorage.getItem('user_id');
    }
    return this.id_user;
  }

  clearUserId(): void {
    this.id_user = null;
    sessionStorage.removeItem('user_id');
  }
}