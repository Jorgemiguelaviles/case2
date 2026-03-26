import { Component, EventEmitter, OnInit, Output } from '@angular/core';
import { Router } from '@angular/router';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { strongPasswordValidator } from '../../../../shared/validators/senha';
import { AuthService } from '../../../../core/services/api-services/auth-service/auth';
import { ApiErrorResponse, CadastroResponse } from '../../../../core/interfaces/DTO/create-userDTO';

@Component({
  selector: 'app-cadastro',
  templateUrl: './cadastro.html',
  styleUrl: './cadastro.css',
  standalone: false,
})
export class CadastroComponent implements OnInit {

  @Output() voltar = new EventEmitter<void>();

  form: FormGroup;
  loadingGoogle = false;
  saindo = false;
  preview: string | ArrayBuffer | null = null;

  errorMessage: string | null = null;
  successMessage: string | null = null;

  constructor(
    private router: Router,
    private fb: FormBuilder,
    private authService: AuthService
  ) {
    this.form = this.fb.group({
      username: ['', [Validators.required, Validators.minLength(3)]],
      email: ['', [Validators.required, Validators.email]],
      senha: ['', [Validators.required, strongPasswordValidator()]],
      avatar: [null]
    });
  }

  voltarLogin() {
    this.voltar.emit();
  }

  onFileSelected(event: any) {
    const file = event.target.files[0];

    if (file) {
      this.form.patchValue({ avatar: file });

      const reader = new FileReader();
      reader.onload = () => {
        this.preview = reader.result;
      };

      reader.readAsDataURL(file);
    }
  }

  ngOnInit(): void {
  // Sempre que o valor de qualquer campo do form mudar...
  this.form.valueChanges.subscribe(() => {
    if (this.errorMessage) {
      this.errorMessage = ''; // Limpa a mensagem de erro
    }
  });
}

criarConta() {
  if (this.form.invalid) {
    this.form.markAllAsTouched();
    return;
  }

  this.errorMessage = null;
  this.successMessage = null;

  // Criamos o FormData para enviar o arquivo (Multipart)
  const formData = new FormData();
  formData.append('username', this.form.get('username')?.value);
  formData.append('email', this.form.get('email')?.value);
  formData.append('senha', this.form.get('senha')?.value);

  // IMPORTANTE: O nome 'avatar' aqui deve ser o mesmo do alias no Python!
  if (this.form.get('avatar')?.value) {
    formData.append('avatar', this.form.get('avatar')?.value);
  }

  this.authService.register(formData).subscribe({
    next: (res: CadastroResponse) => {
      // Agora o VS Code entende 'res.response.id_usuario' sem erro de tipagem
      this.successMessage = res.response.message || 'Cadastro realizado!';
      this.authService.setUserId(res.response.id_usuario);

      if (res.response.token) {
        this.authService.setToken(res.response.token);
      }

      setTimeout(() => {
        this.router.navigate(['/main']);
      }, 5000);
    },

    error: (err: ApiErrorResponse) => {
      console.error('Erro no cadastro:', err);
      
      // Captura o 'detail' que você configurou no Python
      const detail = err.error?.detail;
      
      if (Array.isArray(detail)) {
        this.errorMessage = detail[0].msg; // Erro de validação do Pydantic
      } else {
        this.errorMessage = detail || 'Erro inesperado ao criar conta';
      }
    }
  });
}
}