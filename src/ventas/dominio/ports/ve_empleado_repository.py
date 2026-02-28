from abc import ABC, abstractmethod

class VeEmpleadoRepository(ABC):
    @abstractmethod
    def buscar_por_id(self, id: int) -> Empleado:
        pass
    @abstractmethod
    def buscar_por_dni(self, dni: int) -> Empleado:
        pass
    @abstractmethod
    def buscar_por_nombre(self, nombre: str) -> list[Empleado]:
        pass
    @abstractmethod
    def buscar_por_apellido(self, apellido: str) -> list[Empleado]:
        pass
    