import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Router } from '@angular/router';
import { RegrasComponent } from './regras.component';
import { RouterTestingModule } from '@angular/router/testing';

describe('RegrasComponent', () => {
  let component: RegrasComponent;
  let fixture: ComponentFixture<RegrasComponent>;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(async () => {
    // Criamos o spy para o Router
    routerSpy = jasmine.createSpyObj('Router', ['navigate']);

    await TestBed.configureTestingModule({
      declarations: [RegrasComponent],
      imports: [RouterTestingModule],
      providers: [
        { provide: Router, useValue: routerSpy }
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(RegrasComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve ser criado', () => {
    expect(component).toBeTruthy();
  });

  it('deve navegar para "/main" ao chamar o método voltar()', () => {
    component.voltar();
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/main']);
  });

  it('deve navegar para a seleção de dificuldade ao chamar iniciarJogo()', () => {
    component.iniciarJogo();
    expect(routerSpy.navigate).toHaveBeenCalledWith(['/mastermind/seleciona-dificuldade']);
  });
});