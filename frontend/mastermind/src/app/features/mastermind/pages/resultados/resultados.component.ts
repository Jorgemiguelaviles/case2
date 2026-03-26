import { Component, OnInit } from '@angular/core';
import { Router } from '@angular/router';
import { FormGameService } from '../../../../core/services/form-game/form-game.service';

@Component({
  selector: 'app-resultados',
  standalone: false,
  templateUrl: './resultados.html',
  styleUrls: ['./resultados.css'],
})
export class ResultadosComponent implements OnInit {

  venceu: boolean = false;
  dificuldade: string = 'Médio';
  tempo: string = '02:34';
  pontuacao: number = 0;
  gabarito: string[] = [];

  constructor(
    private router: Router,
    private formGameService: FormGameService
  ) {}

  ngOnInit(): void {
    if (!this.formGameService.isSessionAtiva) {
      this.router.navigate(['/main']);
      return;
    }

    this.formGameService.finalizarSession();

    this.dificuldade = this.formGameService.getDificuldade();
    this.venceu = this.formGameService.getResultadoPartida();
    this.tempo = this.formGameService.getTempoPartida();
    this.gabarito = this.formGameService.getGabarito(); // já retorna string[]

    const pontuacaoStr = this.formGameService.getPontuacao();
    this.pontuacao = pontuacaoStr ? parseInt(pontuacaoStr, 10) : 0;

   
  }

  voltarInicio(): void {
    this.router.navigate(['/main']);
  }
}