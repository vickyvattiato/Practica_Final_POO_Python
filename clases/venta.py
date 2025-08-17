import datetime


class Venta:
    def __init__(self,cliente,lista_productos):
        self.cliente = cliente
        self.lista_productos = lista_productos
        self.fecha = datetime.datetime.now() # Fecha del momento de la venta
        self.total = self.calcular_total 

    def calcular_total(self):
        return sum(producto.precio for producto in self.lista_productos)     
    
    def registrar_venta(self):
        self.cliente.registrar_compra(self) # registrar_compra esta en cliente
        return f'Venta registrada: {self.mostrar_informacion()}'
    
    def mostrar_informacion(self):
        productos = ','.join(producto.nombre for producto in self.lista_productos) # Junto todos los productos con comas (string)
        return f'Cliente: {self.cliente.nombre} \n Productos: {productos} \n Total: {self.total}'
    
