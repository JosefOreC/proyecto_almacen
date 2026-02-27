#Clase Item Venta

from src.ventas.dominio.entidades.ve_producto import Producto

class ItemVenta:
    
    def __init__(self, producto: Producto, cantidad:int):
        self.__producto = producto
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        self.__cantidad = cantidad
        self.__precio_unitario = producto.precio
        self.__descuento = 0
    
    @property
    def descuento(self):
        return self.__descuento
    
    def aplicar_descuento(self, descuento: float):
        if descuento == 0:
            raise ValueError("El descuento no puede ser cero")
        if descuento < 0:
            raise ValueError("El descuento no puede ser negativo")
        self.__descuento = descuento
    
    def remover_descuento(self):
        self.__descuento = 0

    def cambiar_cantidad(self, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        self.__cantidad = cantidad

    @property
    def submonto(self):
        return self.__precio_unitario * self.__cantidad
    
    @property
    def monto(self):
        return self.submonto - self.descuento if self.descuento < self.submonto else 0
        