#Clase ReglaPrecio

from abc import ABC, abstractmethod

class VeReglaPrecio(ABC):
    @abstractmethod
    def es_aplicable(self, precio: float) -> bool:
        pass
    @abstractmethod
    def aplicar(self, precio: float) -> float:
        pass