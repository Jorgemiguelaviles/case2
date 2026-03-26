import { Component, HostListener, OnInit } from '@angular/core';
import { Router } from '@angular/router';
import { FormGameService } from '../../../../core/services/form-game/form-game.service';
import { FormGroup } from '@angular/forms';
import { AuthService } from '../../../../core/services/api-services/auth-service/auth';
import { GameService } from '../../../../core/services/api-services/game-service/game-service';
import { NovoJogoRequest } from '../../../../core/interfaces/DTO/novo-jogo';
import { NovoJogoResponse } from '../../../../core/interfaces/DTO/novo-jogoDTO';

@Component({
  selector: 'app-seleciona-dificuldade',
  templateUrl: './seleciona-dificuldade.html',
  styleUrl: './seleciona-dificuldade.css',
  standalone: false
})
export class SelecionaDificuldadeComponent implements OnInit {

  isBooting = true;
  isSwitchingTab = false;
  form!: FormGroup;

  dificuldadeSelecionada: string | null = null;
configSelecionada: { slots: number; cores: number } | null = null;

dificuldadesConfig: any = {
  facil: { slots: 3, cores: 5 },
  medio: { slots: 4, cores: 6 },
  dificil: { slots: 4, cores: 7 },
  insano: { slots: 5, cores: 7 }
};


  constructor(
    private router: Router,
    private formGameService: FormGameService,
    private authService: AuthService,
    private gameService: GameService
  ) {}

  ngOnInit(): void {
    this.form = this.formGameService.getForm();
    this.setDificuldade(null)

  }

setDificuldade(nivel: string | null) {
  this.dificuldadeSelecionada = nivel;
  this.configSelecionada = nivel ? this.dificuldadesConfig[nivel] : null;

  this.form.get('dificuldade')?.setValue(nivel);
}

// --- Listeners ---
  @HostListener('window:beforeunload', ['$event'])
  confirmExit(event: BeforeUnloadEvent) {
    event.preventDefault();
    event.returnValue = true;
  }



novoJogo() {
    const id_usuario = this.authService.getUserId();
    const dificuldade = this.form.get('dificuldade')?.value;

    // 1. Validação de segurança
    if (!id_usuario || !dificuldade) {
      console.error('Dados incompletos para iniciar o jogo. Verifique se o usuário está logado e a dificuldade selecionada.');
      return;
    }

    const jogoPayload: NovoJogoRequest = {
      id_usuario: String(id_usuario),
      dificuldade: dificuldade
    };

    // ADICIONE ISSO AQUI PARA DEBUGAR:
console.table(jogoPayload);

    // 2. Chamada ao serviço com tipagem explícita <NovoJogoResponse>
    this.gameService.createNovoJogo(jogoPayload).subscribe({
      next: (res: NovoJogoResponse) => {
      


        this.formGameService.setListaCores(res.lista_cores);
        this.formGameService.setNGaps(res.n_de_espacos);
        this.formGameService.setIdPartida(res.id_partida);
        
        // 4. Ativa a sessão e navega
        this.formGameService.ativarSession();
        this.router.navigate(['/mastermind/jogo']);
      },
      error: (err) => {
        // Se der erro 422 aqui, verifique se o 'id_usuario' no console.log acima é um UUID válido
        console.error('Falha ao iniciar nova partida:', err);
      }
    });
  }
}