#Clase Elimar Producto Use Case

from src.ventas.dominio.entidades.ve_venta import Venta

class VeEliminarProductoUseCase:
    def __init__(self):
        pass
    
    def ejecutar(self, venta: Venta, id_producto: int) -> Venta:
        venta.eliminar_item(id_producto)
        return venta