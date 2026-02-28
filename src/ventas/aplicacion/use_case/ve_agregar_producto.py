#Clase Agregar Producto

from src.ventas.dominio.entidades.ve_venta import Venta, ItemVenta
from src.ventas.dominio.ports.ve_producto_repository import VeProductoRepository

class VeAgregarProductoUseCase:
    def __init__(self, producto_repository: VeProductoRepository):
        self.producto_repository = producto_repository
    
    def ejecutar(self, venta: Venta, id_producto: int, cantidad: int) -> Venta:
        producto = self.producto_repository.obtener_por_id(id_producto)
        item = ItemVenta(producto, cantidad)
        venta.agregar_item(item)
        return venta