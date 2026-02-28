#Clase Empleado

class Empleado:
    def __init__(self, id, nombre, apellido, dni):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.dni = dni
    
    def __str__(self):
        return f"{self.id} {self.dni} {self.nombre} {self.apellido}"
    