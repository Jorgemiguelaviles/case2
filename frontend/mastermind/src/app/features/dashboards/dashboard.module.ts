import { NgModule } from "@angular/core";
import { CommonModule } from "@angular/common";
import { DashboardsComponent } from "./dashboards.component";
import { FiltrosGeraisModule } from "./component/filtros-gerais/filtors-gerais.module";
import { GraficosDeTempoModule } from "./component/graficos-de-tempo/graficos-de-tempo.module";
import { DashboardsRoutingModule } from "./dashboarding-routing.module";
import { NavbarModule } from "../../shared/components/navbar/navbar.module";
import { LayoutConteinerModule } from "../../shared/components/layout-conteiner/layout-conteiner.module";
import { PartidasJogadasModule } from "./component/partidas-jogadas/partidas-jogadas.module";

@NgModule({
  declarations: [DashboardsComponent],
  imports: [
    CommonModule,
    FiltrosGeraisModule,
    GraficosDeTempoModule,
    DashboardsRoutingModule,
    NavbarModule,
    LayoutConteinerModule,
    PartidasJogadasModule

  ],
  exports: []
})
export class DashboardsModule { }