#Clase Devolucion

from datetime import datetime

class Devolucion:
    def __init__(self, id_devolucion:int, fecha:datetime, items:list[ItemDevolucion], id_venta, id_empleado, id_cliente):
        self.id_devolucion = id_devolucion
        self.fecha = fecha
        self.id_venta = id_venta
        self.id_empleado = id_empleado
        self.items = items
    

class ItemDevolucion:
    def __init__(self, id_devolucion:int, id_producto, cantidad:int, monto: float, motivo, detalle, estado):
        self.id_devolucion = id_devolucion
        self.id_producto = id_producto
        self.cantidad = cantidad
        self.monto = monto 
        self.motivo = motivo
        self.detalle = detalle
        self.estado = estado

