from clases.producto import Producto
from clases.cliente import Cliente
from clases.inventario import Inventario
from clases.mascota import Perro
from clases.mascota import Gato
from clases.venta import Venta

# Mascota:

def registrar_mascota():
    tipo = input('Ingrese el tipo de mascota (Perro/Gato): ').strip().lower()
    nombre = input('Ingrese el nombre de la mascota: ')
    edad = int(input('Edad de la mascota: '))
    salud = input('Ingrese el estado de salud de la mascota: ')
    precio = float (input('Precio de atencion: '))

    if tipo == 'perro':
        raza = input('Raza del perro: ')
        energia = input('Nivel de energía del Perro (1-10): ')
        mascota = Perro(nombre,edad,salud,precio,raza,energia)
    elif tipo == 'gato':
        raza = input ('Raza del gato: ')
        independencia = input ('Nivel de independencia del gato (1-10): ')
        mascota = Gato (nombre,edad,salud,precio,raza,independencia)
    else:
        print('Tipo de mascota no reconocido')
        return
    
    return mascota

# Producto:

def registrar_producto():
    nombre = input('Ingrese el nombre del producto: ')
    categoria = input('Ingrese la categoría del producto: ')
    while True:
        try:
            precio = float(input('Ingrese el precio del producto: $'))
            break
        except ValueError:
            print("Error: ingrese un número válido para el precio.")
    while True:
        try:
            cantidad = int(input('Ingrese la cantidad del producto: '))
            break
        except ValueError:
            print('Error: ingrese un número válido para la cantidad. ')
    producto = Producto(nombre,categoria,precio,cantidad)
    return producto


# Cliente: 

def registrar_cliente():
    nombre = input('Nombre del cliente: ')
    direccion = input ('Dirección del cliente: ')
    telefono = input ('Telefono del cliente: ')
    cliente = Cliente(nombre, direccion, telefono) # Instanciamos al cliente
    return cliente

# Venta:

# Necesitamos los clientes y el inventario, no se puede empezar sin esos datos
def registrar_venta(clientes,inventario):
    nombre_cliente = input ('Nombre del cliente: ')
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None )
    # Si encuentra el nombre del cliente dentro de los clientes lo devuelve, si no no
    if not cliente:
        print('Cliente no encontrado')
        return
    
    productos = [] # Empiezo una lista para llenar con los productos a comprar (carrito)

    while True:
        nombre_producto = input ('Nombre del producto (deje vacío para finalizar): ')
        if not nombre_producto:
            break # Deja de pedir nombres de productos una vez que se deja el espacio vacío
        producto = next ((p for p in inventario.lista_productos if p.nombre == nombre_producto), None)
        if producto: # Si encuentra un producto con ese nombre
            productos.append(producto) # Agrega el producto encontrado en el inventario a la lista de productos de la venta particular
        else:
            print('Producto no encontrado')
    
    if productos:
        venta= Venta(cliente,productos)
        venta.registrar_venta()
        print('La venta ha sido registrada correctamente')
    else:
        print('No se han registrado productos para la venta')

def mostrar_menu():
    print('\n Menú de gestión de Patas Felices ')
    print('1- Registrar una Mascota')
    print('2- Registrar un Cliente')
    print('3- Registrar un Producto')
    print('4- Registrar una Venta')
    print('5- Mostrar información de una Mascota')
    print('6- Mostrar información de un Cliente')
    print('7- Mostrar información de un Producto')
    print('8- Generar alerta de inventario')
    print('9- Salir')
   
def main():
    mascotas = []
    clientes = []
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input('Elija el número correspondiente a la acción que desee realizar: ')


        if opcion == '1':
            mascota = registrar_mascota() 
            if mascota:
                mascotas.append(mascota)
                print('Mascota registrada correctamente')

            
        elif opcion == '2':
            cliente= registrar_cliente()
            if cliente:
                clientes.append(cliente)
                print('El cliente fue registrado correctamente')


        elif opcion == '3':
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print('Producto registrado correctamente')


        elif opcion == '4':
            registrar_venta(clientes,inventario)


        elif opcion == '5':
            while True:
                nombre_mascota= input('Ingrese el nombre de la mascota: ')
                
                if nombre_mascota == '': # Condición de salida
                    break
                
                mascota_encontrada = next((m for m in mascotas if m.nombre == nombre_mascota),None)
                
                if mascota_encontrada:
                    print(mascota_encontrada.mostrar_informacion())
                    
                    if isinstance(mascota_encontrada, Perro) or isinstance(mascota_encontrada,Gato):
                        print(mascota_encontrada.mostrar_caracteristicas())
                        break
                else:
                    print('La mascota no está registrada, pruebe de nuevo con otro nombre o deje vacío para salir')
        elif opcion == '6':
            while True:
                nombre_cliente = input('Ingrese el nombre del cliente: ')
                
                if nombre_cliente == '': # Condición de salida
                    break
                
                cliente_encontrado = next((c for c in clientes if c.nombre == nombre_cliente),None)
                
                if cliente_encontrado :
                    print(cliente_encontrado .mostrar_informacion())
                    break

                else:
                    print('El cliente no está registrado, pruebe de nuevo con otro nombre o deje vacío para salir')
                
        elif opcion == '7':
            while True:
                nombre_producto = input('Ingrese el nombre del producto: ')
                
                if nombre_producto == '': # Condición de salida
                    break
                
                producto_encontrado = next((p for p in inventario.lista_productos if p.nombre == nombre_producto),None)
                
                if producto_encontrado :
                    print(producto_encontrado.mostrar_informacion())
                    break

                else:
                    print('El producto no está registrado, pruebe de nuevo con otro nombre o deje vacío para salir')
                
        elif opcion == '8':
            umbral_minimo = int(input('Ingrese el umbral mínimo del inventario: '))
            print(inventario.generar_alerta(umbral_minimo))
        elif opcion == '9':
            print('Saliendo del sistema. Gracias por usar Patas Felices App.')
            break
        else:
            print('Opcion no valida. Intente nuevamente')
        seguir = input('Si desea realizar otra acción ingrese SEGUIR, de lo contrario saldrá del sistema. \n').upper()
        if seguir != 'SEGUIR':
            break

if __name__ == '__main__':
    main()

