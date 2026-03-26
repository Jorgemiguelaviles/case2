import { ComponentFixture, TestBed, fakeAsync, tick } from '@angular/core/testing';
import { RankingComponent } from './ranking.component';
import { TrocarAbaService } from '../../core/services/navegation/trocar-aba.service';
import { RankingService } from '../../core/services/api-services/ranking-service/ranking.service';
import { of, throwError } from 'rxjs';
import { NO_ERRORS_SCHEMA } from '@angular/core';

describe('RankingComponent', () => {
  let component: RankingComponent;
  let fixture: ComponentFixture<RankingComponent>;
  let navServiceSpy: jasmine.SpyObj<TrocarAbaService>;
  let rankingServiceSpy: jasmine.SpyObj<RankingService>;

  beforeEach(async () => {
    navServiceSpy = jasmine.createSpyObj('TrocarAbaService', ['navegarComEfeito']);
    rankingServiceSpy = jasmine.createSpyObj('RankingService', ['verifica_ranking']);

    await TestBed.configureTestingModule({
      declarations: [RankingComponent],
      providers: [
        { provide: TrocarAbaService, useValue: navServiceSpy },
        { provide: RankingService, useValue: rankingServiceSpy }
      ],
      schemas: [NO_ERRORS_SCHEMA]
    }).compileComponents();

    fixture = TestBed.createComponent(RankingComponent);
    component = fixture.componentInstance;
  });

  it('deve carregar e mapear os dados do ranking com sucesso', () => {
    const mockRankingBruto = {
      ranking: [
        { posicao: 1, username: 'Jorge', pontuacao: 1000, avatar: 'url1', melhorTempo: '01:00' },
        { posicao: 2, username: 'User2', pontuacao: 900, avatar: '', melhorTempo: '01:10' },
        { posicao: 3, username: 'User3', pontuacao: 800, avatar: 'url3' },
        { posicao: 4, username: 'User4', pontuacao: 700 }
      ]
    };

    rankingServiceSpy.verifica_ranking.and.returnValue(of(mockRankingBruto));

    fixture.detectChanges(); // ngOnInit -> carregarDadosRanking

    expect(component.rankingCompleto.length).toBe(4);
    expect(component.top3.length).toBe(3);
    expect(component.restoDoTop10.length).toBe(1);
    
    // Valida mapeamento e fallback de avatar
    expect(component.rankingCompleto[0].nome).toBe('Jorge');
    expect(component.rankingCompleto[1].avatar).toBe(component.defaultAvatar);
    expect(component.rankingCompleto[3].melhorTempo).toBe(10);
    expect(component.isLoadingData).toBeFalse();
  });

  it('deve lidar com erro na API de ranking', () => {
    spyOn(console, 'error');
    rankingServiceSpy.verifica_ranking.and.returnValue(throwError(() => new Error('Erro 500')));

    fixture.detectChanges();

    expect(component.isLoadingData).toBeFalse();
    expect(console.error).toHaveBeenCalled();
  });

  it('deve substituir a imagem pelo avatar padrão em caso de erro no carregamento (handleImageError)', () => {
    const mockEvent = {
      target: { src: 'url_quebrada.jpg' }
    };

    component.handleImageError(mockEvent);

    expect(mockEvent.target.src).toBe(component.defaultAvatar);
  });

  it('deve usar fallback Base64 se a própria imagem padrão falhar', () => {
    const mockEvent = {
      target: { src: component.defaultAvatar }
    };

    component.handleImageError(mockEvent);

    expect(mockEvent.target.src).toContain('data:image/gif;base64');
  });

  it('deve gerenciar timers de boot no ngOnInit', fakeAsync(() => {
    rankingServiceSpy.verifica_ranking.and.returnValue(of({ ranking: [] }));
    
    component.ngOnInit();
    expect(component.isBooting).toBeTrue();
    
    tick(1200);
    expect(component.isBooting).toBeFalse();
  }));

  it('deve trocar aba com efeito visual', () => {
    component.trocarAbaComEfeito('dashboard');

    expect(component.abaSelecionada).toBe('dashboard');
    expect(navServiceSpy.navegarComEfeito).toHaveBeenCalledWith(
      '/dashboard',
      jasmine.any(Function),
      jasmine.any(Function)
    );
  });
});