import { Component, EventEmitter, Input, OnInit, Output, SimpleChanges, OnChanges } from '@angular/core';
import { FormBuilder, FormGroup, FormArray, Validators } from '@angular/forms';
import { Router } from '@angular/router';

import { FormGameService } from '../../../../../../core/services/form-game/form-game.service';
import { AuthService } from '../../../../../../core/services/api-services/auth-service/auth';
import { ResultadoFeedback } from '../../../../../../core/interfaces/models/ResultadoFeedback';
import { JogadaRequest } from '../../../../../../core/interfaces/DTO/jogadaDTO';

@Component({
  selector: 'app-pinos-selecionados',
  standalone: false,
  templateUrl: './pinos-selecionados.html',
  styleUrl: './pinos-selecionados.css',
})
export class PinosSelecionadosComponent implements OnInit, OnChanges {
  // --- Propriedades de Estado ---
  quantidade: number = 4;
  cores: string[] = ['#ff0000', '#00ff00', '#0000ff', '#ffff00', '#ff00ff', '#00ffff'];
  slots: number[] = [];
  
  // --- Formulários ---
  form!: FormGroup; // Provindo do Service
  formGroupPrincipal!: FormGroup; // Gerencia os pinos localmente

  // --- Inputs e Outputs ---
  @Input() disabled: boolean = false;
  @Input() selecoesExternas: string[] = [];
  
  @Output() venceu_partida = new EventEmitter<boolean>();

  @Output() enviado = new EventEmitter<void>();
  @Output() onEnviar = new EventEmitter<string[]>();

  resultado: ResultadoFeedback = { cinza: 0, brancos: 0 };

  

  constructor(
    private formGameService: FormGameService,
    private router: Router,
    private fb: FormBuilder,
    private authService: AuthService
  ) {
    this.initFormGroup();
  }

  // --- Getters ---
  get pinosArray() {
    return this.formGroupPrincipal.get('pinos') as FormArray;
  }

  // --- Lifecycle Hooks ---
  ngOnInit() {
    this.form = this.formGameService.getFormValue();
    this.quantidade = parseInt(this.formGameService.getNGaps());
    this.cores = this.formGameService.getListaCores();

    // Inicializa os slots após carregar os dados do serviço
    this.buildSlots();
  }

  ngOnChanges(changes: SimpleChanges) {
    if (changes['quantidade']) {
      this.buildSlots();
    }

    if (changes['selecoesExternas'] && this.pinosArray.length > 0) {
      this.selecoesExternas.forEach((cor, i) => {
        if (this.pinosArray.at(i)) {
          this.pinosArray.at(i).setValue(cor);
        }
      });
    }
  }

  // --- Métodos Privados ---
  private initFormGroup() {
    this.formGroupPrincipal = this.fb.group({
      pinos: this.fb.array([])
    });
  }

  private buildSlots() {
    // Limpa o array atual de forma eficiente
    while (this.pinosArray.length !== 0) {
      this.pinosArray.removeAt(0);
    }

    // Cria novos controles com base na quantidade
    for (let i = 0; i < this.quantidade; i++) {
      const valorInicial = this.selecoesExternas[i] || null;
      this.pinosArray.push(this.fb.control(valorInicial, Validators.required));
    }
  }

  // --- Métodos Públicos / Ações ---
  isCompleto(): boolean {
    return this.formGroupPrincipal.valid;
  }

  selecionarCor(index: number, cor: string) {
    if (this.disabled) return;
    this.pinosArray.at(index).setValue(cor);
  }

  enviar() {
  if (this.disabled || this.formGroupPrincipal.invalid) return;

  const arrayCores = this.formGroupPrincipal.value.pinos; // Ex: ['#FF0000', '#00FF00']
  const idPartida = this.formGameService.getIdPartida();

  // Criamos o payload seguindo o DTO
  // O seu back espera uma string: "#FF0000,#00FF00,..."
  const jogadaPayload: JogadaRequest = {
    id_partida: idPartida,
    tentativa: arrayCores.join(',') 
  };

  // Chamamos o service passando o objeto (JSON), não o FormData
  this.formGameService.adicionarTentativa(jogadaPayload).subscribe({
    next: (res) => {
  
      // Ajuste os nomes conforme o que vem no res.response do back
      this.resultado = { 
        cinza: res.cinza, // ou cinzas, cheque seu schema FeedbackTentativa
        brancos: res.brancos 
      };
      
      this.formGameService.setResultadoRodada(this.resultado);

      if(res.vitoria){
        this.venceu_partida.emit(res.vitoria);
      }
      this.enviado.emit();
      this.onEnviar.emit(arrayCores);
    },
    error: (err) => console.error('Erro na jogada:', err)
  });
}


}