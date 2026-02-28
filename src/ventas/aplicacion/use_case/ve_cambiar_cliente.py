#Clase Cambiar Cliente Use Case

from src.ventas.dominio.entidades.ve_venta import Venta
from src.ventas.aplicacion.ports.ve_unit_work import VeUnitWork

class VeCambiarClienteUseCase:
    def __init__(self, unit_work: VeUnitWork):
        self.unit_work = unit_work
    
    def ejecutar(self, venta: Venta, dni_cliente: str) -> Venta:
        with self.unit_work as uw:
            cliente = uw.clientes.buscar_por_dni(dni_cliente)
            venta.asignar_cliente(cliente.id)
        return venta
