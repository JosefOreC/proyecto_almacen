#Clase Confirmar Venta

from src.ventas.aplicacion.ports.ve_unit_work import VeUnitWork
from src.ventas.dominio.entidades.ve_venta import Venta

class VeConfirmarVentaUseCase:
    def __init__(self, unit_work: VeUnitWork):
        self.unit_work = unit_work
    
    def ejecutar(self, venta: Venta) -> Venta:
        with self.unit_work as uw:
            venta.confirmar_venta()
            uw.ventas.guardar(venta)
        return venta
