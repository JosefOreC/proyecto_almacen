from abc import ABC, abstractmethod

class VeVentaRepository(ABC):
    @abstractmethod
    def buscar_por_id(self, id: int) -> Venta:
        pass
    @abstractmethod
    def buscar_por_rango_fecha(self, fecha_inicio: datetime, fecha_fin: datetime) -> list[Venta]:
        pass
    @abstractmethod
    def listar(self) -> list[Venta]:
        pass
    @abstractmethod
    def guardar(self, venta: Venta):
        pass
    @abstractmethod
    def actualizar(self, venta: Venta):
        pass
    @abstractmethod
    def eliminar(self, venta: Venta):
        pass
    @abstractmethod
    def buscar_por_empleado(self, id_empleado: int) -> list[Venta]:
        pass
    @abstractmethod
    def buscar_por_cliente(self, id_cliente: int) -> list[Venta]:
        pass
    @abstractmethod
    def buscar_por_estado(self, estado: str) -> list[Venta]:
        pass
    @abstractmethod
    def obtener_detalle_venta(self, id_venta: int) -> list[ItemVenta]:
        pass
