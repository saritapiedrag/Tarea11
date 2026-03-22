# Sistema de Gestión de Pacientes para Clínica de forma basica

# Funciones para registrar pacientes, programar citas, agregar historial médico y facturar
pacientes = []
citas = []
historiales = []

# Función para registrar un nuevo paciente
def registrar_paciente(nombre, edad, enfermedad):
    # Crear un nuevo paciente con un ID único y agregarlo a la lista de pacientes
    paciente = {
        "id": len(pacientes) + 1,
        "nombre": nombre,
        "edad": edad,
        "enfermedad": enfermedad
    }
    pacientes.append(paciente)

# Función para programar una cita para un paciente
def programar_cita(id_paciente, doctor, hora):
    # Crear una nueva cita con la información del paciente, doctor y hora, y agregarla a la lista de citas
    cita = {
        "paciente": id_paciente,
        "doctor": doctor,
        "hora": hora
    }
    citas.append(cita)

# Función para agregar un historial médico a un paciente
def agregar_historial(id_paciente, descripcion):
    # Crear un nuevo historial médico con la información del paciente y la descripción, 
    # y agregarlo a la lista de historiales
    historial = {
        "paciente": id_paciente,
        "descripcion": descripcion
    }
    historiales.append(historial)

# Función para facturar a un paciente
def facturar(id_paciente, monto):
    print("Factura generada para paciente", id_paciente, "por $", monto)

# Menu para su uso
def menu():
    while True:
        print("\n1. Registrar paciente")
        print("2. Programar cita")
        print("3. Ver pacientes")
        print("4. Ver citas")
        print("5. Ver historial")
        print("6. Facturar paciente")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        # Validar la opción seleccionada y ejecutar la función correspondiente
        # Si la opción es 1, solicitar el nombre, edad y enfermedad del paciente y registrar el paciente
        if opcion == "1":
            nombre = input("Nombre: ")
            edad = int(input("Edad: "))
            enfermedad = input("Enfermedad: ")
            registrar_paciente(nombre, edad, enfermedad)

        # Si la opción es 2, solicitar el ID del paciente, el nombre del doctor y la hora de la cita, 
        # y programar la cita
        elif opcion == "2":
            id_paciente = int(input("ID paciente: "))
            doctor = input("Doctor: ")
            hora = input("Hora: ")
            programar_cita(id_paciente, doctor, hora)

        # Si la opción es 3, mostrar la lista de pacientes registrados
        elif opcion == "3":
            print(pacientes)
        
        # Si la opción es 4, mostrar la lista de citas programadas
        elif opcion == "4":
            print(citas)

        # Si la opción es 5, mostrar el historial médico de un paciente
        elif opcion == "5":
            id_paciente = int(input("ID paciente: "))
            for h in historiales:
                if h["paciente"] == id_paciente:
                    print(h["descripcion"])

        # Si la opción es 6, facturar a un paciente
        elif opcion == "6":
            id_paciente = int(input("ID paciente: "))
            monto = float(input("Monto a facturar: "))
            facturar(id_paciente, monto)

        # Si la opción es 7, salir del programa
        elif opcion == "7":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida, por favor intente de nuevo.")

menu()

# Desventajas:
# - No hay validación de datos, lo que puede llevar a errores o datos inconsistentes
# - No hay manejo de errores, lo que puede hacer que el programa se caiga si se ingresan datos incorrectos
# - No hay una estructura clara para almacenar y gestionar los datos, 
#   lo que puede dificultar la escalabilidad y el mantenimiento del programa
# - No hay separación de responsabilidades, lo que puede hacer que el código sea difícil de entender 
#   y modificar en el futuro
