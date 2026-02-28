#Clase Unit Work

from abc import ABC, abstractmethod
from src.ventas.dominio.ports.ve_venta_repository import VeVentaRepository
from src.ventas.dominio.ports.ve_producto_repository import VeProductoRepository
from src.ventas.dominio.ports.ve_empleado_repository import VeEmpleadoRepository
from src.ventas.dominio.ports.ve_cliente_repository import VeClienteRepository
from src.ventas.dominio.ports.ve_devolucion_repository import VeDevolucionRepository

class VeUnitWork(ABC):
    ventas: VeVentaRepository
    productos: VeProductoRepository
    empleados: VeEmpleadoRepository
    clientes: VeClienteRepository
    devoluciones: VeDevolucionRepository


    @abstractmethod
    def __enter__(self):
        pass
    @abstractmethod
    def __exit__(self, exc_type, exc_val, exc_tb):
        pass
    @abstractmethod
    def commit(self):
        pass
    @abstractmethod
    def rollback(self):
        pass