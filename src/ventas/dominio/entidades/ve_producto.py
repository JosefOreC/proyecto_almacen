#Clase Producto

class Producto:
    def __init__(self, id, nombre, precio, marca, modelo, categoria):
        self.__id = id
        self.__nombre = nombre
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero")
        self.__precio = precio
        self.__marca = marca
        self.__modelo = modelo
        self.__categoria = categoria

    def __str__(self):
        return f"{self.__id} {self.__nombre} {self.__precio}"

    @property
    def id(self):
        return self.__id
    
    @property
    def nombre(self):
        return self.__nombre
    
    @property
    def precio(self):
        return self.__precio