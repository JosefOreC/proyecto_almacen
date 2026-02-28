#Clase Servicio Inventario

from src.ventas.excepciones.ve_excepciones import StockInsuficienteError, VentaNoConfirmable, DataBaseError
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
            raise VentaNoConfirmable(f"Stock insuficiente para el producto {item.producto.nombre}")
        except DataBaseError as e:
            raise VentaNoConfirmable(f"No se pudo modificar el producto {item.producto.nombre}: {e}")

