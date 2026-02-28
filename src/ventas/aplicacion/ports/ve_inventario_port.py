#Clase Inventario Port

from abc import ABC, abstractmethod

class VeInventarioPort(ABC):
    @abstractmethod
    def aumentar_stock(self, id_producto: int, cantidad: int):
        pass
    @abstractmethod
    def disminuir_stock(self, id_producto: int, cantidad: int):
        pass