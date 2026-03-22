# Sistema de compras básico


# Funciones para buscar productos, agregar al carrito y pagar

# Lista de productos disponibles
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 1000, "stock": 5},
    {"id": 2, "nombre": "Mouse", "precio": 20, "stock": 10}
]

# Carrito de compras
carrito = []

# Función para buscar un producto por nombre
def buscar_producto(nombre):
    # Buscar el producto en la lista de productos y devolverlo si se encuentra, 
    # de lo contrario devolver None
    for p in productos:
        if p["nombre"] == nombre:
            return p
    return None

# Función para agregar un producto al carrito
def agregar_carrito(nombre, cantidad):
    # Buscar el producto por nombre
    producto = buscar_producto(nombre)

    # Si el producto se encuentra, revisar si hay suficiente stock para la cantidad solicitada.
    if producto:
        #Revisar si hay suficiente stock
        # Si no hay suficiente stock, mostrar un mensaje de error y no agregar el producto al carrito
        if producto["stock"] < cantidad:
            print("No hay suficiente stock para el producto", nombre)
            return
        # Si hay suficiente stock, agregar el producto al carrito con la cantidad solicitada 
        # y reducir el stock del producto en consecuencia
        else:
            carrito.append({"producto": producto, "cantidad": cantidad})
            # Reducir el stock del producto
            producto["stock"] -= cantidad
    # Si el producto no se encuentra, mostrar un mensaje de error
    else:
        print("Producto no encontrado")

# Función para pagar el carrito de compras
def pagar():
    # Calcular el total a pagar sumando el precio de cada producto multiplicado 
    # por su cantidad en el carrito
    total = 0
    # Recorrer cada item en el carrito y sumar su precio al total
    for item in carrito:
        total += item["producto"]["precio"] * item["cantidad"]
    print("Total a pagar:", total)

# Menu para su uso
def menu():
    while True:
        print("\n1. Agregar al carrito")
        print("2. Buscar producto")
        print("3. Pagar")
        print("4. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            cantidad = int(input("Cantidad: "))
            agregar_carrito(nombre, cantidad)

        elif opcion == "2":
            nombre = input("Nombre del producto: ")
            producto = buscar_producto(nombre)
            if producto:
                print(f"Producto encontrado: {producto['nombre']}, Precio: {producto['precio']}, Stock: {producto['stock']}")
            else:
                print("Producto no encontrado")

        elif opcion == "3":
            pagar()
        elif opcion == "4":
            break
        else:
            print("Opción inválida")

menu()
