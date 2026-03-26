import { ComponentFixture, TestBed } from '@angular/core/testing';

import { FormGameService } from './form-game.service';

describe('FormGame', () => {
  let component: FormGameService;
  let fixture: ComponentFixture<FormGameService>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [FormGameService]
    })
    .compileComponents();

    fixture = TestBed.createComponent(FormGameService);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
