from abc import ABC, abstractmethod

class VeClienteRepository(ABC):
    @abstractmethod
    def guardar(self, cliente: Cliente):
        pass
    @abstractmethod
    def buscar_por_id(self, id: int) -> Cliente:
        pass
    @abstractmethod
    def buscar_por_dni(self, dni: int) -> Cliente:
        pass
    @abstractmethod
    def buscar_por_nombre(self, nombre: str) -> list[Cliente]:
        pass
    @abstractmethod
    def buscar_por_apellido(self, apellido: str) -> list[Cliente]:
        pass
    