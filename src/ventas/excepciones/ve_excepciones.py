#Clase Excepcion Stock Error

class StockInsuficienteError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

class DataBaseError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)