import { ComponentFixture, TestBed } from '@angular/core/testing';
import { TimerComponent } from './timer.component';

describe('TimerComponent', () => {
  let component: TimerComponent;
  let fixture: ComponentFixture<TimerComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      declarations: [TimerComponent]
    }).compileComponents();

    fixture = TestBed.createComponent(TimerComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve ser criado', () => {
    expect(component).toBeTruthy();
  });

  it('deve formatar 0 segundos como "00:00"', () => {
    component.tempo = 0;
    expect(component.formatarVisual()).toBe('00:00');
  });

  it('deve formatar segundos abaixo de 10 com zero à esquerda', () => {
    component.tempo = 5;
    expect(component.formatarVisual()).toBe('00:05');
  });

  it('deve formatar minutos e segundos corretamente', () => {
    // 65 segundos = 01:05
    component.tempo = 65;
    expect(component.formatarVisual()).toBe('01:05');
  });

  it('deve formatar tempos altos corretamente', () => {
    // 600 segundos = 10:00
    component.tempo = 600;
    expect(component.formatarVisual()).toBe('10:00');
  });

  it('deve renderizar o tempo formatado no template', () => {
    component.tempo = 125; // 02:05
    fixture.detectChanges(); // Atualiza o HTML
    
    const compiled = fixture.nativeElement as HTMLElement;
    // Verifica se o texto formatado aparece no componente renderizado
    expect(compiled.textContent).toContain('02:05');
  });
});