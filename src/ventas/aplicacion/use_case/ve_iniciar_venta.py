#Clase Listar Ventas

from src.ventas.dominio.entidades.ve_venta import Venta

class VeIniciarVentaUseCase:
    def __init__(self):
        pass
    
    def ejecutar(self, id_empleado: int, id_cliente: int=None) -> Venta:
        venta = Venta(id_empleado, id_cliente)
        venta.iniciar_venta()
        return venta