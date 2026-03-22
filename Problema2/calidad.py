# Sistema de compras con calidad de código

# Funciones para buscar productos, agregar al carrito y pagar, 
# con una estructura clara y manejo de excepciones

# Clase de producto con atributos y métodos para manejar el inventario
class Producto:
    def __init__(self, id, nombre, precio, stock, categoria):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.categoria = categoria

# Clase de usuario para representar a los clientes del sistema
class Usuario:
    def __init__(self, id, nombre):
        self.id = id
        self.nombre = nombre

# Clase de carrito para manejar los productos seleccionados por el usuario
class Carrito:
    # Inicializar el carrito con una lista vacía de items
    def __init__(self):
        self.items = []

    # Función para agregar un producto al carrito, verificando que haya suficiente stock 
    # y manejando excepciones si no es así
    def agregar_producto(self, producto, cantidad):
        # Verificar que haya suficiente stock para la cantidad solicitada,
        # si no hay suficiente stock, lanzar una excepción
        if producto.stock < cantidad:
            raise Exception("Stock insuficiente")
        
        # Si hay suficiente stock, agregar el producto al carrito con la cantidad solicitada
        self.items.append({"producto": producto, "cantidad": cantidad})

    # Función para ver el contenido del carrito, mostrando el nombre del producto, la cantidad y el subtotal,
    # y calculando el total a pagar
    def ver_carrito(self):
        # Si el carrito está vacío, mostrar un mensaje indicando que el carrito está vacío
        if not self.items:
            print("Carrito vacío")
            return
        
        total = 0
        # Recorrer cada item en el carrito y mostrar su información, sumando el subtotal al total
        for item in self.items:
            subtotal = item["producto"].precio * item["cantidad"]
            total += subtotal
            print(f"{item['producto'].nombre} x{item['cantidad']} = ${subtotal}")
        # Mostrar el total a pagar al final del carrito
        print("Total:", total)


# Clase de inventario para manejar los productos disponibles en el sistema
class Inventario:
    # Inicializar el inventario con un diccionario de productos y 
    # un contador para asignar IDs únicos a cada producto
    def __init__(self):
        self.productos = {}
        self.siguiente_id = 1

    # Función para agregar un nuevo producto al inventario, creando una instancia de Producto
    # y asignándole un ID único, luego agregándolo al diccionario de productos
    def agregar_producto(self, nombre, precio, stock, categoria):
        # Crear una nueva instancia de Producto con un ID único y agregarla al diccionario de productos
        producto = Producto(self.siguiente_id, nombre, precio, stock, categoria)
        self.productos[self.siguiente_id] = producto
        self.siguiente_id += 1
    
    # Función para listar todos los productos disponibles en el inventario, mostrando su ID, nombre, 
    # precio, stock y categoría
    def listar_productos(self):
        # Recorrer el diccionario de productos y mostrar la información de cada producto
        if not self.productos:
            print("No hay productos en el inventario")
            return
        
        for p in self.productos.values():
            print(f"ID:{p.id} | {p.nombre} | ${p.precio} | Stock:{p.stock} | {p.categoria}")

    # Función para buscar un producto por su ID, 
    # devolviendo el producto si se encuentra o None si no se encuentra
    def buscar_producto(self, id):
        return self.productos.get(id)
    
# Clase de servicio de pago para manejar el proceso de pago
class PagoService:
    def procesar_pago(self, monto):
        if monto <= 0:
            raise Exception("Monto inválido")
        print("Pago procesado correctamente ✅")

# Clase principal del sistema de ecommerce que integra todas las funcionalidades
class SistemaEcommerce:
    # Inicializar el sistema con un inventario, un carrito, un usuario y una lista de pedidos
    def __init__(self):
        self.inventario = Inventario()
        self.carrito = Carrito()
        self.usuario = Usuario(1, "Cliente")
        self.pedidos = []

    # Función para agregar un producto al carrito, buscando el producto por su ID 
    # y manejando excepciones si el producto no existe o no hay suficiente stock
    def agregar_al_carrito(self, id_producto, cantidad):
        # Buscar el producto en el inventario por su ID
        producto = self.inventario.buscar_producto(id_producto)
        # Si el producto no existe, lanzar una excepción
        if not producto:
            raise Exception("Producto no existe")
        
        # Agregar el producto al carrito, lo que puede lanzar una excepción si no hay suficiente stock
        self.carrito.agregar_producto(producto, cantidad)

    # Función para realizar la compra, que procesa el pago y actualiza el stock de los productos,
    # manejando excepciones si el carrito está vacío o si ocurre un error en el proceso de pago
    def realizar_compra(self):
        # Verificar que el carrito no esté vacío antes de intentar procesar el pago
        if not self.carrito.items:
            raise Exception("Carrito vacío")
        
        # Calcular el total a pagar sumando el precio de cada producto multiplicado 
        # por su cantidad en el carrito
        total = sum(item["producto"].precio * item["cantidad"] for item in self.carrito.items)

        # Intentar procesar el pago y actualizar el stock de los productos, 
        # manejando cualquier excepción que pueda ocurrir
        try:
            pago = PagoService()
            pago.procesar_pago(total)

            # Descontar stock
            for item in self.carrito.items:
                item["producto"].stock -= item["cantidad"]

            self.pedidos.append(self.carrito.items)
            self.carrito = Carrito()

            print("Compra realizada con éxito 🛒")

        # Manejar cualquier excepción que ocurra durante el proceso de pago o actualización de stock
        except Exception as e:
            print("Error:", e)

# Menu para su uso
def menu():
    # Crear una instancia del sistema de ecommerce para manejar las operaciones
    sistema = SistemaEcommerce()

    while True:
        print("\n1. Agregar producto al inventario")
        print("2. Ver productos")
        print("3. Agregar al carrito")
        print("4. Ver carrito")
        print("5. Comprar")
        print("6. Salir")

        opcion = input("Seleccione: ")

        try:
            if opcion == "1":
                nombre = input("Nombre: ")
                precio = float(input("Precio: "))
                stock = int(input("Stock: "))
                categoria = input("Categoría: ")
                sistema.inventario.agregar_producto(nombre, precio, stock, categoria)

            elif opcion == "2":
                sistema.inventario.listar_productos()

            elif opcion == "3":
                id_producto = int(input("ID producto: "))
                cantidad = int(input("Cantidad: "))
                sistema.agregar_al_carrito(id_producto, cantidad)

            elif opcion == "4":
                sistema.carrito.ver_carrito()

            elif opcion == "5":
                sistema.realizar_compra()

            elif opcion == "6":
                break

        except Exception as e:
            print("Error:", e)

menu()
