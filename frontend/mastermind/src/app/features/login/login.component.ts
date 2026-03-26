import { Component, HostListener } from '@angular/core';
import { Router } from '@angular/router';
import { ApiError, LoginResponse } from '../../core/interfaces/models/login';
import { AuthService } from '../../core/services/api-services/auth-service/auth';
import { LoginRequestDTO, LoginResponseDTO } from '../../core/interfaces/DTO/authDTO';

@Component({
  selector: 'app-login',
  templateUrl: './login.html',
  styleUrls: ['./login.css'],
  standalone: false,
})
export class LoginComponent {
  // --- Estados de Animação e Fluxo ---
  fase: 'intro' | 'login' = 'intro';
  piscando = false;
  esconderTexto = false;
  animouTitulo = false;
  animando = false;
  tela: 'login' | 'cadastro' | 'recuperar' = 'login';
  private iniciou = false;

  // --- Estados de Feedback ---
  isLoading = false;
  errorMessage: string | null = null;

  // --- Dados dos Formulários ---
  loginData = { username: '', senha: '' };
  cadastroData = { nome: '', email: '', senha: '' };
  avatarSelecionado: File | null = null;

  constructor(private authService: AuthService, private router: Router) {}

  @HostListener('document:keydown')
  @HostListener('document:click')
  iniciar() {
    if (this.fase !== 'intro' || this.iniciou) return;
    this.iniciou = true;
    this.piscando = true;
    setTimeout(() => this.esconderTexto = true, 1000);
    setTimeout(() => this.animouTitulo = true, 1300);
    setTimeout(() => this.fase = 'login', 2200);
  }

  // --- LOGIN (JSON) ---
onLogin() {
  this.prepararChamada();

  const payload: LoginRequestDTO = {
    username: this.loginData.username,
    senha: this.loginData.senha
  };

  this.authService.login(payload).subscribe({
    next: (res: LoginResponseDTO) => {
      this.isLoading = false;
    

      this.authService.setToken(res.response.token);
      this.authService.setUserId(res.response.user.id_user);

      // this.router.navigate(['/dashboard']);
    },
    error: (err: any) => this.tratarErro(err)
  });
}

  // --- CADASTRO (FormData) ---
  onCadastro() {
    this.prepararChamada();

    const formData = new FormData();
    formData.append('nome', this.cadastroData.nome);
    formData.append('email', this.cadastroData.email);
    formData.append('senha', this.cadastroData.senha);
    
    // O nome do campo aqui deve ser IGUAL ao que o FastAPI espera (ex: 'file')
    if (this.avatarSelecionado) {
      formData.append('file', this.avatarSelecionado);
    }

    this.authService.register(formData).subscribe({
      next: () => {
        this.isLoading = false;
        alert('Cadastro realizado com sucesso!'); // Feedback simples
        this.trocarTela('login');
      },
      error: (err: ApiError) => this.tratarErro(err)
    });
  }

  onFileSelected(event: any) {
    const file = event.target.files[0];
    if (file) this.avatarSelecionado = file;
  }

  // --- HELPERS ---
  private prepararChamada() {
    this.isLoading = true;
    this.errorMessage = null;
  }

  private tratarErro(err: ApiError) {
    this.isLoading = false;
    // Pega a mensagem detalhada que você configurou no ErrorResponse do Python
    this.errorMessage = err.error?.detail || 'Ocorreu um erro inesperado.';
    console.error('Erro na operação:', this.errorMessage);
  }

  trocarTela(nova: 'login' | 'cadastro' | 'recuperar') {
    this.errorMessage = null; // Limpa erros ao trocar de tela
    this.animando = true;
    setTimeout(() => {
      this.tela = nova;
      this.animando = false;
    }, 400);
  }
}