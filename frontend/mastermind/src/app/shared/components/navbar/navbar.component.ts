import { Component, EventEmitter, Input, Output } from '@angular/core';
import { Router } from '@angular/router';

@Component({
  selector: 'app-navbar',
  standalone: false,
  templateUrl: './navbar.html',
  styleUrls: ['./navbar.css'],
})
export class NavbarComponent {
  @Input() isBooting: boolean = true;
  @Input() isSwitchingTab: boolean = false;
  @Input() abaSelecionada: 'main' | 'ranking' | 'dashboard' | 'logout' = 'main';
  @Output() onTrocarAba = new EventEmitter<'main' | 'ranking' | 'dashboard'>();

  menuOpen = false;

  constructor(private router: Router) {}

  trocarAba(novaAba: 'main' | 'ranking' | 'dashboard') {
    this.onTrocarAba.emit(novaAba);
  }

  toggleMenu() {
    this.menuOpen = !this.menuOpen;
  }

  fecharMobile() {
    if (window.innerWidth < 768) {
      this.menuOpen = false;
    }
  }

  logoutClicked() {
    // aqui você pode limpar tokens ou dados de usuário se quiser
    // depois redireciona para /login
    this.router.navigate(['/login']);
  }
}