#Clase Servicio Inventario

from src.ventas.excepciones.ve_excepciones import StockInsuficienteError
from src.ventas.dominio.puertos.ve_producto_repository import VeProductoRepository
from src.ventas.excepciones.ve_excepciones import *
from src.ventas.aplicacion.ports.ve_inventario_port import VeInventarioPort

class VeServicioInventario:
    def __init__(self, inventario_port: VeInventarioPort):
        self.inventario_port = inventario_port
    
    def aumentar_stock(self, items):   
        for item in items:
            self.inventario_port.aumentar_stock(item.producto.id, item.cantidad)

    def disminuir_stock_venta(self, items):
        try:
            for item in items:
                self.inventario_port.disminuir_stock(item.producto.id, item.cantidad)   
        except StockInsuficienteError as e:
            raise VentaNoConfirmable(f"Stock insuficiente para el producto {item.producto.id}")
