import { NgModule } from "@angular/core";
import { CommonModule } from "@angular/common";
import { FiltrosGeraisComponent } from "./filtros-gerais.component";
import { ReactiveFormsModule } from "@angular/forms";

@NgModule({
  declarations: [FiltrosGeraisComponent],
  imports: [
    CommonModule,
    ReactiveFormsModule
  ],
  exports: [FiltrosGeraisComponent]
})
export class FiltrosGeraisModule { }