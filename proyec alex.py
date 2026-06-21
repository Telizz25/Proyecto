# Registro de estudiantes Teliz (alex)
class Estudiante:
    print("\n--- TELIZ GLOBAL ACADEMY ---")
    def __init__(self, nombre, edad, matricula):
        self.nombre = nombre
        self.edad = edad
        self.matricula = matricula
        self.materias = {}

    def agregar_materia(self, materia, calificacion):
        self.materias[materia] = calificacion

    def calcular_promedio(self):
        if len(self.materias) == 0:
            return 0
        return sum(self.materias.values()) / len(self.materias)


# Lista de estudiantes
estudiantes = []


# 1. Registrar estudiante
def registrar_estudiante():
    print("\n--- Registrar Estudiante ---")
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    matricula = input("Matrícula: ")

    estudiante = Estudiante(nombre, edad, matricula)
    estudiantes.append(estudiante)

    print("\n✅ Estudiante registrado correctamente.")
    print("↩ Regresando al menú de opciones...\n")


# 2. Agregar materias y calificaciones
def agregar_materias():
    if len(estudiantes) == 0:
        print("\n❌ No hay estudiantes registrados.")
        return

    print("\n--- Agregar Materias y Calificaciones ---")

    for i, estudiante in enumerate(estudiantes):
        print(f"{i + 1}. {estudiante.nombre}")

    opcion = int(input("Seleccione el estudiante: "))

    if opcion < 1 or opcion > len(estudiantes):
        print("❌ Opción no válida.")
        return

    estudiante = estudiantes[opcion - 1]

    print("\nEscriba 'fin' para terminar.")

    while True:
        materia = input("Materia: ")

        if materia.lower() == "fin":
            break

        calificacion = float(input("Calificación: "))
        estudiante.agregar_materia(materia, calificacion)

    print("\n✅ Materias agregadas correctamente.")
    print("↩ Regresando al menú de opciones...\n")


# 3. Mostrar estudiantes registrados
def mostrar_estudiantes():
    if len(estudiantes) == 0:
        print("\n❌ No hay estudiantes registrados.")
        return

    print("\n===== ESTUDIANTES REGISTRADOS =====")

    for estudiante in estudiantes:
        print("\n---------------------------")
        print("Nombre:", estudiante.nombre)
        print("Edad:", estudiante.edad)
        print("Matrícula:", estudiante.matricula)

        if len(estudiante.materias) == 0:
            print("Sin materias registradas.")
        else:
            print("Materias y calificaciones:")
            for materia, calificacion in estudiante.materias.items():
                print(f"- {materia}: {calificacion}")

            print(
                f"Promedio individual: {estudiante.calcular_promedio():.2f}"
            )


# 4. Calcular promedio general
def promedio_general():
    suma = 0
    cantidad = 0

    for estudiante in estudiantes:
        for calificacion in estudiante.materias.values():
            suma += calificacion
            cantidad += 1

    if cantidad == 0:
        print("\n❌ No hay calificaciones registradas.")
    else:
        promedio = suma / cantidad
        print(f"\n📊 Promedio general del grupo: {promedio:.2f}")


# 5. Menú principal
while True:
    print("\n========== MENÚ ==========")
    print("1. Registrar estudiante")
    print("2. Agregar materias y calificaciones")
    print("3. Mostrar estudiantes registrados")
    print("4. Calcular promedio general")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_estudiante()

    elif opcion == "2":
        agregar_materias()

    elif opcion == "3":
        mostrar_estudiantes()

    elif opcion == "4":
        promedio_general()

    elif opcion == "5":
        print("\n👋 Programa finalizado.")
        break

    else:
        print("\n❌ Opción no válida. Intente nuevamente.")