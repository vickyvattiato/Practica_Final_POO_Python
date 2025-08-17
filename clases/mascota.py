class Mascota:
    def __init__(self,nombre,edad,salud,precio):
        self.nombre = nombre
        self.edad = edad
        self.salud = salud
        self.precio = precio

    def actualizar_informacion(self,edad =  None , salud = None , precio = None):
        if edad: # Si tenemos el dato de la edad
            self.edad = edad # Que se actualice con el valor ingresado
        if salud:
            self.salud = salud
        if precio:
            self.precio = precio

    def mostrar_informacion(self):
        return f'Mascota: {self.nombre} \n Edad: {self.edad} \n Salud: {self.salud} \n Precio: {self.precio}'

class Perro(Mascota): # Hereda de Mascota
    def __init__(self, nombre, edad, salud, precio, raza, energia): # Agregamos atributos propios de Perro
        super().__init__(nombre,edad,salud,precio) # super es la super clase Mascota
        self.raza = raza
        self.energia = energia

    def mostrar_caracteristicas(self):
        return f'Raza: {self.raza} \n Nivel de energia: {self.energia}'

class Gato(Mascota): # Hereda de Mascota
    def __init__(self, nombre, edad, salud, precio, raza, independencia): # Agregamos atributos propios de Perro
        super().__init__(nombre,edad,salud,precio) # super es la super clase Mascota
        self.raza = raza
        self.independencia = independencia

    def mostrar_caracteristicas(self):
        return f'Raza: {self.raza} \n Independencia: {self.independencia}'
    



