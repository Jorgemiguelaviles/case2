import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { ReactiveFormsModule, FormBuilder } from '@angular/forms';
import { PinosSelecionadosComponent } from './pinos-selecionados.component';
import { FormGameService } from '../../../../../../core/services/form-game/form-game.service';
import { RouterTestingModule } from '@angular/router/testing';
import { of, throwError } from 'rxjs';
import { SimpleChange } from '@angular/core';

describe('PinosSelecionadosComponent', () => {
  let component: PinosSelecionadosComponent;
  let fixture: ComponentFixture<PinosSelecionadosComponent>;
  let formGameServiceSpy: jasmine.SpyObj<FormGameService>;

  beforeEach(async () => {
    // Mock do Service que gerencia o estado do jogo
    const spy = jasmine.createSpyObj('FormGameService', [
      'getFormValue', 
      'getNGaps', 
      'getListaCores', 
      'getIdPartida', 
      'adicionarTentativa', 
      'setResultadoRodada'
    ]);

    await TestBed.configureTestingModule({
      declarations: [PinosSelecionadosComponent],
      imports: [ReactiveFormsModule, RouterTestingModule],
      providers: [
        FormBuilder,
        { provide: FormGameService, useValue: spy }
      ]
    }).compileComponents();

    formGameServiceSpy = TestBed.inject(FormGameService) as jasmine.SpyObj<FormGameService>;
    
    // Configuração padrão dos mocks antes de cada teste
    formGameServiceSpy.getFormValue.and.returnValue({});
    formGameServiceSpy.getNGaps.and.returnValue('4');
    formGameServiceSpy.getListaCores.and.returnValue(['#ff0000', '#00ff00']);
    formGameServiceSpy.getIdPartida.and.returnValue('partida-123');

    fixture = TestBed.createComponent(PinosSelecionadosComponent);
    component = fixture.componentInstance;
  });

  it('deve inicializar slots com base na quantidade do service no ngOnInit', () => {
    fixture.detectChanges(); // Aciona ngOnInit
    expect(component.pinosArray.length).toBe(4);
    expect(component.cores).toContain('#ff0000');
  });

  it('deve reconstruir slots quando a quantidade mudar via Input', () => {
    fixture.detectChanges();
    component.quantidade = 6;
    
    // Simula a mudança do @Input()
    component.ngOnChanges({
      quantidade: new SimpleChange(4, 6, false)
    });

    expect(component.pinosArray.length).toBe(6);
  });

  it('deve atualizar valores dos pinos quando selecoesExternas mudar', () => {
    fixture.detectChanges();
    const coresExternas = ['#ff0000', '#00ff00', '#0000ff', '#ffff00'];
    
    component.ngOnChanges({
      selecoesExternas: new SimpleChange([], coresExternas, false)
    });
    component.selecoesExternas = coresExternas;
    
    // Como selecoesExternas não atualiza o form sozinha no ngOnChanges sem lógica extra:
    expect(component.pinosArray.at(0).value).toBe('#ff0000');
  });

  it('deve permitir selecionar uma cor apenas se não estiver desabilitado', () => {
    fixture.detectChanges();
    component.disabled = false;
    component.selecionarCor(0, '#00ff00');
    expect(component.pinosArray.at(0).value).toBe('#00ff00');

    component.disabled = true;
    component.selecionarCor(0, '#ff0000');
    expect(component.pinosArray.at(0).value).toBe('#00ff00'); // Não mudou
  });

  it('deve enviar a jogada e emitir eventos de sucesso/vitória', () => {
    fixture.detectChanges();
    // Preenche o form para ficar válido
    component.pinosArray.controls.forEach(control => control.setValue('#ff0000'));
    
    const mockRes = { cinza: 4, brancos: 0, vitoria: true };
    formGameServiceSpy.adicionarTentativa.and.returnValue(of(mockRes));
    
    spyOn(component.venceu_partida, 'emit');
    spyOn(component.enviado, 'emit');

    component.enviar();

    expect(formGameServiceSpy.adicionarTentativa).toHaveBeenCalledWith({
      id_partida: 'partida-123',
      tentativa: '#ff0000,#ff0000,#ff0000,#ff0000'
    });
    expect(component.resultado.cinza).toBe(4);
    expect(component.venceu_partida.emit).toHaveBeenCalledWith(true);
    expect(component.enviado.emit).toHaveBeenCalled();
  });

  it('deve lidar com erro ao enviar jogada', () => {
    fixture.detectChanges();
    component.pinosArray.controls.forEach(control => control.setValue('#ff0000'));
    formGameServiceSpy.adicionarTentativa.and.returnValue(throwError(() => new Error('Erro API')));
    spyOn(console, 'error');

    component.enviar();

    expect(console.error).toHaveBeenCalledWith('Erro na jogada:', jasmine.any(Error));
  });

  it('deve validar se o formulário está completo', () => {
    fixture.detectChanges();
    expect(component.isCompleto()).toBeFalse(); // Inicia vazio
    
    component.pinosArray.controls.forEach(control => control.setValue('#ffffff'));
    expect(component.isCompleto()).toBeTrue();
  });
});