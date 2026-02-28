from abc import ABC, abstractmethod

class VeProductoRepository(ABC):
    @abstractmethod
    def buscar_por_id(self, id: int) -> Producto:
        pass
    @abstractmethod
    def buscar_por_nombre(self, nombre: str) -> list[Producto]:
        pass
    @abstractmethod
    def listar(self) -> list[Producto]:
        pass
    