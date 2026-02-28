#Clase Venta
from datetime import datetime
from .ve_estado_venta import EstadoVenta
from .ve_item_venta import ItemVenta
from src.ventas.excepciones.ve_excepciones import FlujoVentaError, ItemVentaError, NoItemVenta

class Venta:
    def __init__(self, id_empleado, fecha_inicio:datetime, fecha_fin:datetime=None, items:list[ItemVenta] | None = None
            ,estado: EstadoVenta = EstadoVenta.EN_PROCESO, id=None , id_cliente=None, version=0):
        self.__id = id
        self.__fecha_inicio = fecha_inicio
        self.__id_empleado = id_empleado
        self.__id_cliente = id_cliente
        self.__version = version
        if type(estado) != EstadoVenta:
            raise ValueError("El estado debe ser un EstadoVenta")
        self.__estado = estado
        self.__items = items if items is not None else []
        self.__fecha_fin = fecha_fin
    
    def agregar_item(self, item: ItemVenta):
        if self.__estado != EstadoVenta.EN_PROCESO:
            raise FlujoVentaError("La venta no esta en proceso")
        if item.producto.id in [i.producto.id for i in self.__items]:
            raise ItemVentaError("El item ya esta en la venta")
        self.__items.append(item)
    
    def cambiar_cantidad_item(self, id_producto: int, cantidad: int):
        if self.__estado not in [EstadoVenta.EN_PROCESO, EstadoVenta.PENDIENTE]:
            raise FlujoVentaError("La venta no esta en proceso o pendiente")
        if self.__items == []:
            raise NoItemVenta("La venta no tiene items")
        for item in self.__items:
            if item.producto.id == id_producto:
                item.cambiar_cantidad(cantidad)
                return
        raise ItemVentaError("El item no esta en la venta")

    def eliminar_item(self, id_producto: int):
        if self.estado not in [EstadoVenta.EN_PROCESO, EstadoVenta.PENDIENTE]:
            raise FlujoVentaError(f"La venta esta en un estado no modificable: {self.__estado}")
        if self.__items == []:
            raise NoItemVenta("La venta no tiene items")
        for i in self.__items:
            if i.producto.id == id_producto:
                self.__items.remove(i)
                return
        raise ItemVentaError("El item no esta en la venta")
    
    def __str__(self):
        return f"{self.__id} {self.__fecha_inicio} {self.__id_empleado} {self.__id_cliente} {self.__total}"

    @property
    def estado(self):
        return self.__estado

    def asignar_cliente(self, id_cliente: int):
        self.__id_cliente = id_cliente

    def asignar_empleado(self, id_empleado: int):
        self.__id_empleado = id_empleado

    def iniciar_venta(self):
        self.__fecha_inicio = datetime.now()
        self.__estado = EstadoVenta.EN_PROCESO
    
    def finalizar_venta(self):
        if self.__estado != EstadoVenta.CONFIRMADA:
            raise FlujoVentaError("La venta no esta confirmada")
        self.__fecha_fin = datetime.now()
        self.__estado = EstadoVenta.FINALIZADA
        return self.__items
    
    def cancelar_venta(self):
        if self.__estado == EstadoVenta.FINALIZADA:
            raise FlujoVentaError("La venta no se puede cancelar porque ya está finalizada.")
        if self.__estado == EstadoVenta.CANCELADA:
            raise FlujoVentaError("La venta no se puede cancelar porque ya está cancelada.")
        self.__fecha_fin = datetime.now()
        self.__estado = EstadoVenta.CANCELADA
        return self.__items
    
    def desconfirmar_venta(self):
        if self.__estado != EstadoVenta.CONFIRMADA:
            raise FlujoVentaError("La venta no esta confirmada")
        self.__estado = EstadoVenta.PENDIENTE

    def confirmar_venta(self):
        if self.__estado not in [EstadoVenta.EN_PROCESO, EstadoVenta.PENDIENTE]:
            raise FlujoVentaError("La venta no esta en proceso o pendiente")
        if self.__items == []:
            raise NoItemVenta("La venta no tiene items")
        self.__estado = EstadoVenta.CONFIRMADA

    def forzar_estado(self, estado: EstadoVenta):
        if estado == EstadoVenta.EN_PROCESO:
            raise FlujoVentaError("La venta no se puede forzar a EN PROCESO")
        self.__estado = estado

    @property
    def impuesto(self):
        return self.subtotal * 0.18

    @property
    def subtotal(self):
        return sum(item.monto for item in self.__items)

    @property
    def total(self):
        return self.subtotal + self.impuesto

