class Inventario:
    def __init__ (self):
        self.lista_productos = []

    def agregar_producto(self,producto):
        self.lista_productos.append(producto)

    def actualizar_inventario(self,nombre_producto,cantidad):
        for prod in self.lista_productos: # prod es cada vuelta al bucle
            if prod.nombre == nombre_producto:
                prod.actualizar_cantidad(cantidad=cantidad) # actualizar_cantidad esta en producto.py

    def generar_alerta(self,umbral_minimo):
        alertas = [prod.nombre for prod in self.lista_productos if prod.cantidad < umbral_minimo]
        # Solo se va a agregar si la cantidad < umbral
        return f'Productos por debajo del umbral: {','.join(alertas)}' if alertas else 'No hay ningun producto por debajo del umbral mínimo'
    