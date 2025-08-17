class Producto:
    def __init__(self,nombre,categoria,precio,cantidad):
        self.nombre = nombre 
        self.categoria = categoria 
        self.precio = precio 
        self.cantidad = cantidad 
    
    def actualizar_informacion(self, cantidad):
        self.cantidad = cantidad

    def mostrar_informacion(self):
        return f'Producto: {self.nombre} \n Categoría: {self.categoria} \n Precio: {self.precio} \n Cantidad: {self.cantidad} '

