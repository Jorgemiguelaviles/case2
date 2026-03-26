import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http'; // Importe o HttpClient real
import { NovoJogoResponse } from '../../../interfaces/DTO/novo-jogoDTO';
import { environment } from '../../../../../enviroments/dev';
import { DashboardRequestPayload } from '../../../interfaces/DTO/DashboardRequestPayload';

@Injectable({
  providedIn: 'root',
})
export class DashboardService {

    private baseUrl = environment.apiUrl;

    constructor(
    private http: HttpClient,
    ) {}


buscarRelatorios(payload: DashboardRequestPayload): any {
  return this.http.post<NovoJogoResponse>(
    `${this.baseUrl}/relatorios/partidas`,
    payload,
    {
      headers: { 'Content-Type': 'application/json' }
    }
  );
}
  
}