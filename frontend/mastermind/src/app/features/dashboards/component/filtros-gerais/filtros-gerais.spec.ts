import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { ReactiveFormsModule, FormBuilder } from '@angular/forms';
import { FiltrosGeraisComponent } from './filtros-gerais.component';

describe('FiltrosGeraisComponent', () => {
  let component: FiltrosGeraisComponent;
  let fixture: ComponentFixture<FiltrosGeraisComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      declarations: [FiltrosGeraisComponent],
      imports: [ReactiveFormsModule],
      providers: [FormBuilder]
    }).compileComponents();

    fixture = TestBed.createComponent(FiltrosGeraisComponent);
    component = fixture.componentInstance;
  });

  it('deve ser criado e inicializar o formulário com a data de hoje', () => {
    fixture.detectChanges(); // Roda o ngOnInit
    expect(component).toBeTruthy();
    expect(component.hoje).toMatch(/\d{4}-\d{2}-\d{2}/); // Valida formato YYYY-MM-DD
  });

  it('deve aplicar os valores iniciais vindos do @Input no formulário', () => {
    const inputFake = {
      tipo_filtro: 'todos',
      categoria: 'pontos',
      data_inicio: '2026-01-01',
      data_fim: '2026-03-01'
    };
    
    component.filtroInicial = inputFake;
    fixture.detectChanges(); // Roda o ngOnInit e o patchValue

    expect(component.filtroForm.value).toEqual(inputFake);
  });

  it('deve emitir o novo filtro quando o formulário mudar após o debounceTime', fakeAsync(() => {
    fixture.detectChanges();
    
    // Monitora o EventEmitter do Output
    spyOn(component.mudouFiltro, 'emit');

    // Altera um valor no formulário
    component.filtroForm.patchValue({ categoria: 'ranking' });

    // O debounceTime é de 500ms. Se não esperarmos, não emite.
    tick(499);
    expect(component.mudouFiltro.emit).not.toHaveBeenCalled();

    // Passou dos 500ms
    tick(1);
    expect(component.mudouFiltro.emit).toHaveBeenCalledWith(jasmine.objectContaining({
      categoria: 'ranking'
    }));
  }));

  it('não deve emitir o filtro se os valores forem idênticos (distinctUntilChanged)', fakeAsync(() => {
    fixture.detectChanges();
    spyOn(component.mudouFiltro, 'emit');

    const valorAtual = component.filtroForm.value;
    
    // Seta o mesmo valor novamente
    component.filtroForm.patchValue(valorAtual);
    tick(600);

    // Graças ao distinctUntilChanged, não deve ter emitido nada
    expect(component.mudouFiltro.emit).not.toHaveBeenCalled();
  }));

  it('deve validar o formulário como inválido se o validator customizado falhar', () => {
    // Nota: Aqui assumimos que o datasConsistentesValidator verifica se fim < inicio
    component.filtroForm.patchValue({
      data_inicio: '2026-03-25',
      data_fim: '2026-03-20' // Data fim antes da início
    });

    fixture.detectChanges();
    
    // Se o seu validador estiver funcionando, o form deve estar inválido
    // Caso o teste falhe aqui, verifique a lógica do datasConsistentesValidator
    expect(component.filtroForm.valid).toBeFalse();
  });
});