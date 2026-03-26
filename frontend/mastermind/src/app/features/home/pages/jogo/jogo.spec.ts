import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Router } from '@angular/router';
import { JogoComponent } from './jogo.component';

describe('JogoComponent', () => {
  let component: JogoComponent;
  let fixture: ComponentFixture<JogoComponent>;
  let routerSpy: jasmine.SpyObj<Router>;

  beforeEach(async () => {
    // Criamos um Spy para o Router para não navegar de verdade durante o teste
    routerSpy = jasmine.createSpyObj('Router', ['navigate']);

    await TestBed.configureTestingModule({
      declarations: [JogoComponent],
      providers: [
        { provide: Router, useValue: routerSpy }
      ]
    }).compileComponents();

    fixture = TestBed.createComponent(JogoComponent);
    component = fixture.componentInstance;
  });

  it('deve ser criado', () => {
    fixture.detectChanges();
    expect(component).toBeTruthy();
  });

  it('deve navegar para a rota definida no @Input ao iniciar o jogo', () => {
    const rotaTeste = '/partida/facil';
    component.rota = rotaTeste;
    
    component.iniciarJogo();

    // Verifica se o router foi chamado com o array contendo a rota do Input
    expect(routerSpy.navigate).toHaveBeenCalledWith([rotaTeste]);
  });

  it('deve navegar para a rota de tutorial ao chamar irParaTutorial', () => {
    component.irParaTutorial();

    expect(routerSpy.navigate).toHaveBeenCalledWith(['/tutorial']);
  });

  it('deve iniciar com mostrarTutorial como falso', () => {
    expect(component.mostrarTutorial).toBeFalse();
  });
});