#Clase Cancelar Venta

from src.ventas.aplicacion.ports.ve_unit_work import VeUnitWork
from src.ventas.dominio.entidades.ve_venta import Venta, EstadoVenta
from src.ventas.aplicacion.servicios.ve_servicio_inventario import VeServicioInventario

class VeCancelarVentaUseCase:
    def __init__(self, unit_work: VeUnitWork):
        self.unit_work = unit_work
    
    def ejecutar(self, venta: Venta) -> Venta:
        with self.unit_work as uw:
            if venta.estado == EstadoVenta.EN_PROCESO:
                return None
            if venta.estado == EstadoVenta.CONFIRMADA:
                VeServicioInventario(uw.inventario_port).aumentar_stock(venta.items)
            venta.cancelar_venta()
            uw.ventas.actualizar(venta)
        return venta