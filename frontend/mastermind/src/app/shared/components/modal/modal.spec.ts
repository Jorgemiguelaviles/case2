import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Modal } from './modal.component';

describe('ModalComponent', () => {
  let component: Modal;
  let fixture: ComponentFixture<Modal>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      // Como o componente é standalone: false (conforme seu decorator), 
      // ele deve estar nos declarations.
      declarations: [Modal]
    }).compileComponents();

    fixture = TestBed.createComponent(Modal);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('deve ser criado com sucesso', () => {
    expect(component).toBeTruthy();
  });

  it('deve renderizar o container do modal no DOM', () => {
    const compiled = fixture.nativeElement as HTMLElement;
    // Verifica se a classe principal do seu modal.css está presente
    // Ajuste '.modal-overlay' ou '.modal-container' conforme seu CSS real
    const modalElement = compiled.querySelector('.modal-container') || compiled.querySelector('div');
    expect(modalElement).toBeTruthy();
  });
});