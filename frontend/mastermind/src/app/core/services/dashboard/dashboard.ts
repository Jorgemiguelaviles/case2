import { Injectable } from '@angular/core';
import { BehaviorSubject } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class DashboardDataService {
  // Criamos "Subjects" que guardam o estado e emitem mudanças
  private pizzaSource = new BehaviorSubject<any>(null);
  private barrasSource = new BehaviorSubject<any>(null);
  private tempoSource = new BehaviorSubject<any>(null);

  // Observables que os componentes vão assinar
  pizza$ = this.pizzaSource.asObservable();
  barras$ = this.barrasSource.asObservable();
  tempo$ = this.tempoSource.asObservable();

  setDados(chave: 'pizza' | 'barras' | 'tempo', valor: any) {
    if (chave === 'pizza') this.pizzaSource.next(valor);
    if (chave === 'barras') this.barrasSource.next(valor);
    if (chave === 'tempo') this.tempoSource.next(valor);
  }

  // Getter para caso precise do valor atual sem assinar
  getDados(chave: 'pizza' | 'barras' | 'tempo') {
    if (chave === 'pizza') return this.pizzaSource.getValue();
    if (chave === 'barras') return this.barrasSource.getValue();
    if (chave === 'tempo') return this.tempoSource.getValue();
    return null;
  }
}