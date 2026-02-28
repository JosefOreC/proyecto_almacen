from abc import ABC, abstractmethod

class VeDevolucionRepository(ABC):
    @abstractmethod
    def buscar_por_id(self, id: int) -> Devolucion:
        pass
    @abstractmethod
    def buscar_por_rango_fecha(self, fecha_inicio: datetime, fecha_fin: datetime) -> list[Devolucion]:
        pass
    @abstractmethod
    def listar(self) -> list[Devolucion]:
        pass
    @abstractmethod
    def guardar(self, devolucion: Devolucion):
        pass
    @abstractmethod
    def actualizar(self, devolucion: Devolucion):
        pass
    @abstractmethod
    def eliminar(self, devolucion: Devolucion):
        pass
    @abstractmethod
    def buscar_por_venta(self, id_venta: int) -> list[Devolucion]:
        pass
    @abstractmethod
    def buscar_por_empleado(self, id_empleado: int) -> list[Devolucion]:
        pass
    @abstractmethod
    def buscar_por_cliente(self, id_cliente: int) -> list[Devolucion]:
        pass
    