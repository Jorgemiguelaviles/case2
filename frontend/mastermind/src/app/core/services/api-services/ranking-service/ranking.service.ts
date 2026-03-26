import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../../../../enviroments/dev';

@Injectable({
  providedIn: 'root'
})
export class RankingService {

private baseUrl = environment.apiUrl;

  constructor(private http: HttpClient) {}

verifica_ranking(): Observable<any> {


  return this.http.get(`${this.baseUrl}/recupera_ranking`);
}


}