#Clase Excepcion Stock Error

class StockInsuficienteError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class DataBaseError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class FlujoVentaError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class ItemVentaError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class VentaNoConfirmable(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class NoItemVenta(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)