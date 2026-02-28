#Clase Desconfirmar Venta

from src.ventas.aplicacion.ports.ve_unit_work import VeUnitWork

class VeDesconfirmarVentaUseCase:
    def __init__(self, unit_work: VeUnitWork, ):
        self.unit_work = unit_work
    
    def ejecutar(self, id_venta) -> Venta:
        with self.unit_work as uw:
            venta = uw.ventas.obtener_por_id(id_venta)
            venta.desconfirmar_venta()
            uw.ventas.actualizar(venta)
        return venta