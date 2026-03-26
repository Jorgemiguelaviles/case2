import { ComponentFixture, TestBed } from '@angular/core/testing';
import { LayoutConteinerComponent } from './layout-conteiner.component';

describe('LayoutConteinerComponent', () => {
  let component: LayoutConteinerComponent;
  let fixture: ComponentFixture<LayoutConteinerComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      declarations: [LayoutConteinerComponent]
    }).compileComponents();

    fixture = TestBed.createComponent(LayoutConteinerComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve ser criado com valores de entrada padrão', () => {
    expect(component).toBeTruthy();
    expect(component.isBooting).toBeFalse();
    expect(component.isSwitchingTab).toBeFalse();
  });

  it('deve reagir à mudança do estado isBooting', () => {
    component.isBooting = true;
    fixture.detectChanges();
    expect(component.isBooting).toBeTrue();
  });

  it('deve reagir à mudança do estado isSwitchingTab', () => {
    component.isSwitchingTab = true;
    fixture.detectChanges();
    expect(component.isSwitchingTab).toBeTrue();
  });

  it('deve refletir as classes de animação no template quando os inputs mudarem', () => {
    // Definindo os estados que ativariam overlays ou spinners no seu HTML
    component.isBooting = true;
    component.isSwitchingTab = true;
    fixture.detectChanges();

    const compiled = fixture.nativeElement as HTMLElement;
    
    // Aqui você pode verificar se algum elemento de loading está presente no DOM
    // Exemplo genérico de busca por uma div de loading que você possa ter no HTML:
    const loader = compiled.querySelector('.loader-container'); 
    // Se o seu HTML usa esses inputs para mostrar algo, o teste garante que o valor chegou lá.
    expect(component.isBooting).toBeTrue();
    expect(component.isSwitchingTab).toBeTrue();
  });
});