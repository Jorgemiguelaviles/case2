import { ComponentFixture, TestBed } from '@angular/core/testing';
import { PinosCertosComponent } from './pinos-certos.component';
import { SimpleChange } from '@angular/core';

describe('PinosCertosComponent', () => {
  let component: PinosCertosComponent;
  let fixture: ComponentFixture<PinosCertosComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      declarations: [PinosCertosComponent]
    }).compileComponents();

    fixture = TestBed.createComponent(PinosCertosComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve ser criado com valores padrão', () => {
    expect(component).toBeTruthy();
    expect(component.resultado).toEqual({ cinza: 2, brancos: 2 });
  });

  it('deve gerar o feedbackArray corretamente com cinzas e brancos', () => {
    component.resultado = { cinza: 3, brancos: 1 };
    component.slots = [1, 2, 3, 4]; // 4 slots no total

    const resultado = component.feedbackArray;

    expect(resultado.length).toBe(4);
    expect(resultado[0]).toBe('cinza');
    expect(resultado[1]).toBe('cinza');
    expect(resultado[2]).toBe('cinza');
    expect(resultado[3]).toBe('brancos');
  });

  it('deve usar o fallback de tamanho quando slots não for definido', () => {
    component.slots = undefined;
    component.resultado = { cinza: 1, brancos: 1 };

    // totalSlots será 1 + 1 = 2
    expect(component.feedbackArray.length).toBe(2);
    expect(component.feedbackArray).toEqual(['cinza', 'brancos']);
  });

  it('deve limitar o array ao número de slots disponíveis (slice)', () => {
    // Caso o backend mande mais pinos que o tabuleiro suporta
    component.slots = [1, 2]; // Apenas 2 slots
    component.resultado = { cinza: 2, brancos: 2 }; // Total 4

    const resultado = component.feedbackArray;

    expect(resultado.length).toBe(2);
    expect(resultado).toEqual(['cinza', 'cinza']); // Prioriza os cinzas
  });

  it('deve lidar com valores nulos ou indefinidos no objeto resultado', () => {
    // @ts-ignore: Testando resiliência contra dados mal formados do backend
    component.resultado = { cinza: null, brancos: undefined };
    component.slots = [1, 2, 3, 4];

    expect(component.feedbackArray).toEqual([]);
  });

  it('deve disparar o log no ngOnChanges quando o resultado mudar', () => {
    spyOn(console, 'log');
    
    // Simulando o ciclo de vida do Angular manualmente
    component.resultado = { cinza: 4, brancos: 0 };
    component.ngOnChanges({
      resultado: new SimpleChange(null, component.resultado, true)
    });

    expect(console.log).toHaveBeenCalledWith('Dados recebidos no Filho:', component.resultado);
  });

  it('deve retornar o feedback completo se totalSlots for 0 ou negativo', () => {
    component.slots = [];
    component.resultado = { cinza: 2, brancos: 1 };
    
    // Como slots.length é 0, totalSlots vira 2 + 1 = 3 (fallback)
    expect(component.feedbackArray.length).toBe(3);
  });
});