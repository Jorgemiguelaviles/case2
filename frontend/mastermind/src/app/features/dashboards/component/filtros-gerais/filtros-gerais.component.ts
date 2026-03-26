import { Component, Input, Output, EventEmitter, OnInit } from '@angular/core';
import { FormBuilder, FormGroup } from '@angular/forms';
import { debounceTime, distinctUntilChanged } from 'rxjs/operators';

@Component({
  selector: 'app-filtros-gerais',
  templateUrl: './filtros-gerais.html',
  styleUrls: ['./filtros-gerais.css'],
  standalone: false
})
export class FiltrosGeraisComponent implements OnInit {

  hoje: string = '';
  
  // O Pai pode setar valores iniciais se quiser
  @Input() filtroInicial: any = {
    tipo_filtro: 'meu',
    categoria: 'partidas',
    data_inicio: '',
    data_fim: ''
  };

  // O Filho emite o formulário completo sempre que algo muda
  @Output() mudouFiltro = new EventEmitter<any>();

  filtroForm: FormGroup;
  

  constructor(private fb: FormBuilder) {
  // pega data local do Brasil (ou do navegador)
  const hojeLocal = new Date();
  const ano = hojeLocal.getFullYear();
  const mes = String(hojeLocal.getMonth() + 1).padStart(2, '0');
  const dia = String(hojeLocal.getDate()).padStart(2, '0');
  this.hoje = `${ano}-${mes}-${dia}`;

  this.filtroForm = this.fb.group({
    tipo_filtro: [''],
    categoria: [''],
    data_inicio: [''],
    data_fim: ['']
  },{ 
  });
}

  

  ngOnInit(): void {
    this.filtroForm.get('data_fim')?.valueChanges.subscribe(val => {});

    // Aplica os valores que vieram do Pai
    if (this.filtroInicial) {
      this.filtroForm.patchValue(this.filtroInicial);
    }

    // Monitora mudanças e avisa o Pai
    this.filtroForm.valueChanges.pipe(
      debounceTime(500), // Evita múltiplas chamadas enquanto o usuário digita
      distinctUntilChanged((prev, curr) => JSON.stringify(prev) === JSON.stringify(curr))
    ).subscribe(valores => {
      this.mudouFiltro.emit(valores);
    });
  }
}