import { EventEmitter, Output } from '@angular/core';
import { Component } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { AuthService } from '../../../../core/services/api-services/auth-service/auth';
import { Router } from '@angular/router';

@Component({
  selector: 'app-logar',
  templateUrl: './logar.html',
  styleUrl: './logar.css',
  standalone: false,
})
export class LogarComponent {
@Output() Recuperar = new EventEmitter<void>();
@Output() Cadastro = new EventEmitter<void>();
errorMessage: string | null = null;
successMessage: string | null = null;


form: FormGroup;
  saindo = false;

  constructor(private fb: FormBuilder,
    private authService: AuthService,
    private router: Router,
  ) {
    this.form = this.fb.group({
  usuario: ['', [Validators.required]],
  senha: ['', [Validators.required]]
});
  }

logar(): void {
  this.errorMessage = null;
  this.successMessage = null;

  const dados = this.form.value;

  this.authService.login({
    username: dados.usuario,
    senha: dados.senha
  }).subscribe({
    next: (res: any) => {
    
      // 1. Salva os dados
      const userId = res?.response?.user?.id_usuario || res?.id_usuario;
      const token = res?.response?.token || res?.token;

      if (userId) this.authService.setUserId(userId);
      
      if (token) {
        this.authService.setToken(token);
     
      }

      this.successMessage = res?.message || 'Acesso autorizado. Iniciando sistemas...';
      this.saindo = true; // Ativa a animação de saída que você tem no HTML

      // 2. Navegação com delay para a animação
      setTimeout(() => {
       
        this.router.navigate(['/main']).then(nav => {
          if(nav) {
        
          } else {
            console.error('Falha na navegação! Verifique se a rota /main existe.');
          }
        }).catch(err => {
          console.error('Erro na navegação:', err);
        });
      }, 1000);
    },
    error: (err: any) => {
      console.error('Erro no login:', err);
      this.errorMessage = err?.error?.detail?.detail || 'Credenciais inválidas ou falha no servidor.';
    }
  });
}
  abrirCadastro() {
  this.Cadastro.emit();}

}
