import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Router } from '@angular/router';
import { NavbarComponent } from './navbar.component';
import { RouterTestingModule } from '@angular/router/testing';

describe('NavbarComponent', () => {
  let component: NavbarComponent;
  let fixture: ComponentFixture<NavbarComponent>;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(async () => {
    routerSpy = jasmine.createSpyObj('Router', ['navigate']);

    await TestBed.configureTestingModule({
      declarations: [NavbarComponent],
      imports: [RouterTestingModule],
      providers: [
        { provide: Router, useValue: routerSpy }
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(NavbarComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve iniciar com o menu fechado', () => {
    expect(component.menuOpen).toBeFalse();
  });

  it('deve alternar o estado do menu ao chamar toggleMenu', () => {
    component.toggleMenu();
    expect(component.menuOpen).toBeTrue();
    
    component.toggleMenu();
    expect(component.menuOpen).toBeFalse();
  });

  it('deve emitir a nova aba ao chamar trocarAba', () => {
    spyOn(component.onTrocarAba, 'emit');
    
    component.trocarAba('dashboard');
    
    expect(component.onTrocarAba.emit).toHaveBeenCalledWith('dashboard');
  });

  it('deve navegar para login ao clicar em logout', () => {
    component.logoutClicked();
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/login']);
  });

  it('deve fechar o menu mobile se a largura da janela for menor que 768px', () => {
    // Simula ambiente mobile
    spyOnProperty(window, 'innerWidth').and.returnValue(500);
    component.menuOpen = true;

    component.fecharMobile();

    expect(component.menuOpen).toBeFalse();
  });

  it('NÃO deve fechar o menu se a largura da janela for desktop (>= 768px)', () => {
    // Simula ambiente desktop
    spyOnProperty(window, 'innerWidth').and.returnValue(1024);
    component.menuOpen = true;

    component.fecharMobile();

    expect(component.menuOpen).toBeTrue(); // Mantém aberto
  });

  it('deve refletir as propriedades de entrada (@Input)', () => {
    component.isBooting = false;
    component.isSwitchingTab = true;
    component.abaSelecionada = 'ranking';
    
    fixture.detectChanges();

    expect(component.isBooting).toBeFalse();
    expect(component.isSwitchingTab).toBeTrue();
    expect(component.abaSelecionada).toBe('ranking');
  });
});