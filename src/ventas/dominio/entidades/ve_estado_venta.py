from enum import Enum

class EstadoVenta(Enum):
    EN_PROCESO = "En Proceso"
    PENDIENTE = "Pendiente"
    CONFIRMADA = "Confirmada"
    CANCELADA = "Cancelada"
    FINALIZADA = "Finalizada"