#Clase Cancelar Venta

from src.ventas.aplicacion.ports.ve_unit_work import VeUnitWork
from src.ventas.dominio.entidades.ve_venta import Venta, EstadoVenta

class VeCancelarVentaUseCase:
    def __init__(self, unit_work: VeUnitWork):
        self.unit_work = unit_work
    
    def ejecutar(self, venta: Venta) -> Venta:
        if venta.estado == EstadoVenta.EN_PROCESO:
            return None
        with self.unit_work as uw:
            venta.cancelar_venta()
            uw.ventas.actualizar(venta)
        return venta