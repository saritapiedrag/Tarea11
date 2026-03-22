# Sistema de Gestión de Pacientes para Clínica de forma calidad

# Clases para representar pacientes, citas, historiales médicos y el sistema de gestión de la clínica

# Clase para representar un paciente
class Paciente:
    def __init__(self, id, nombre, edad):
        if edad <= 0:
            raise ValueError("Edad inválida")
        self.id = id
        self.nombre = nombre
        self.edad = edad

# Clase para representar una cita médica
class Cita:
    def __init__(self, paciente_id, doctor, hora):
        self.paciente_id = paciente_id
        self.doctor = doctor
        self.hora = hora

# Clase para representar un historial médico
# Cada historial está asociado a un paciente y contiene una descripción de su historial médico
class Historial:
    def __init__(self, paciente_id, descripcion):
        self.paciente_id = paciente_id
        self.descripcion = descripcion

# Clase para representar el sistema de gestión de la clínica
# Contiene métodos para registrar pacientes, programar citas, agregar historiales médicos y facturar
class SistemaClinica:
    def __init__(self):
        self.pacientes = {}
        self.citas = []
        self.historiales = []
        self.id_siguiente = 1 # Para asignar IDs únicos a los pacientes

    # PACIENTES
    # Método para registrar un nuevo paciente, validando que la edad sea positiva y asignando un ID único
    def registrar_paciente(self, nombre, edad):
        if edad <= 0:
            raise ValueError("Edad inválida")

        id_paciente = self.id_siguiente
        self.pacientes[id_paciente] = Paciente(id_paciente, nombre, edad)
        self.id_siguiente += 1

        print(f"Paciente registrado con ID: {id_paciente}")

    # CITAS
    # Método para programar una cita para un paciente, validando que el paciente exista y 
    # que el horario no esté ocupado
    def programar_cita(self, paciente_id, doctor, hora):
        if paciente_id not in self.pacientes:
            raise Exception("Paciente no registrado")

        ###Validar horario ocupado
        # Recorremos las citas existentes para verificar si el doctor 
        # ya tiene una cita programada a esa hora
        for cita in self.citas:
            if cita.doctor == doctor and cita.hora == hora:
                raise Exception("Horario ocupado")

        nueva_cita = Cita(paciente_id, doctor, hora)
        self.citas.append(nueva_cita)

    # HISTORIAL
    # Método para agregar un historial médico a un paciente, validando que el paciente exista
    def agregar_historial(self, paciente_id, descripcion):
        if paciente_id not in self.pacientes:
            raise Exception("Paciente no existe")
        
        # Creamos un nuevo historial médico con la información del paciente y la descripción,
        self.historiales.append(Historial(paciente_id, descripcion))

    # FACTURACIÓN
    # Método para facturar a un paciente, validando que el monto sea positivo
    def facturar(self, paciente_id, monto):
        if monto <= 0:
            raise ValueError("Monto inválido")
        print(f"Factura para paciente {paciente_id}: ${monto}")

    # VER PACIENTES
    # Método para mostrar la lista de pacientes registrados, validando que haya pacientes registrados
    def ver_pacientes(self):
        # Si no hay pacientes registrados, mostramos un mensaje indicando que no hay pacientes
        if not self.pacientes:
            print("No hay pacientes registrados")
            return
        
        # Si hay pacientes registrados, recorremos la lista de pacientes y mostramos su información
        for paciente in self.pacientes.values():
            print(f"ID: {paciente.id}, Nombre: {paciente.nombre}, Edad: {paciente.edad}")

    # VER CITAS
    # Método para mostrar la lista de citas programadas, validando que haya citas programadas
    def ver_citas(self):
        # Si no hay citas programadas, mostramos un mensaje indicando que no hay citas
        if not self.citas:
            print("No hay citas registradas")
            return
        
        # Si hay citas programadas, recorremos la lista de citas y mostramos su información
        for cita in self.citas:
            print(f"Paciente ID: {cita.paciente_id}, Doctor: {cita.doctor}, Hora: {cita.hora}")

    # VER HISTORIAL DE UN PACIENTE
    # Método para mostrar el historial médico de un paciente, validando que el paciente exista y 
    # que tenga historial médico registrado
    def ver_historial(self, paciente_id):
        # Validamos que el paciente exista
        if paciente_id not in self.pacientes:
            raise Exception("Paciente no existe")

        encontrados = False
        for h in self.historiales:
            if h.paciente_id == paciente_id:
                print(f"- {h.descripcion}")
                encontrados = True

        if not encontrados:
            print("No hay historial para este paciente")


# Menu para su uso
# El menú permite al usuario interactuar con el sistema de gestión de la clínica, 
# seleccionando opciones para registrar pacientes, programar citas, agregar historiales médicos, 
# ver pacientes, ver citas, ver historial de un paciente y facturar pacientes.
def menu():
    # Creamos una instancia del sistema de gestión de la clínica
    sistema = SistemaClinica()

    while True:
        print("\n1. Registrar paciente")
        print("2. Programar cita")
        print("3. Agregar historial")
        print("4. Ver pacientes")
        print("5. Ver citas")
        print("6. Ver historial de paciente")
        print("7. Facturar paciente")
        print("8. Salir")

        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                nombre = input("Nombre: ")
                edad = int(input("Edad: "))
                sistema.registrar_paciente(nombre, edad)

            elif opcion == "2":
                id_paciente = int(input("ID paciente: "))
                doctor = input("Doctor: ")
                hora = input("Hora: ")
                sistema.programar_cita(id_paciente, doctor, hora)

            elif opcion == "3":
                id_paciente = int(input("ID paciente: "))
                descripcion = input("Descripción médica: ")
                sistema.agregar_historial(id_paciente, descripcion)

            elif opcion == "4":
                sistema.ver_pacientes()

            elif opcion == "5":
                sistema.ver_citas()

            elif opcion == "6":
                id_paciente = int(input("ID paciente: "))
                sistema.ver_historial(id_paciente)

            elif opcion == "7":
                id_paciente = int(input("ID paciente: "))
                monto = float(input("Monto a facturar: "))
                sistema.facturar(id_paciente, monto)

            elif opcion == "8":
                break

        except Exception as e:
            print("Error:", e)

menu()

# El código ha sido refactorizado para mejorar su calidad, 
# agregando validaciones, manejo de excepciones y mejorando la estructura del código.
# Se han agregado comentarios para explicar la funcionalidad de cada parte del código y 
# se han implementado métodos adicionales para mostrar la información de pacientes, 
# citas e historiales médicos.
