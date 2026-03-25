# Crear el diccionario vacio
estudiantes = {}

# Agregar datos
def agregar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ") 
    nota = float(input("Ingrese la nota del estudiante: "))
    estudiantes[nombre] = nota
    print("Estudiante agregado correctamente.\n")

    # Mostrar datos
def mostrar_estudiantes():
        if len(estudiantes) == 0:
            print("No hay estudiantes registrados.\n")
        else:
            print("Lista de estudiantes:") 
            for nombre, nota in estudiantes.items():
                print(f"{nombre}: {nota}")
                print()  

 # Buscar estudiante
def buscar_estudiante():
    nombre = input("Ingrese el nombre a buscar: ")  
    if nombre in estudiantes:
        print(f"La nota de {nombre} es {estudiantes[nombre]}\n")
    else:
        print("Estudiante no encontrado.\n") 

 # Eliminar estudiante
def eliminar_estudiante():
    nombre = input("Ingrese el nombre a eliminar:" ) 
    if nombre in estudiantes:
        del estudiantes[nombre]  
        print("Estudiante eliminado.\n") 
    else:
        print("Estudiante no encontrado.\n")

 # Menu principal   
while True:
    print("===MENU===") 
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Buscar estudiante")
    print("4. Eliminar estudiante")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_estudiante()
    elif opcion == "2":
        mostrar_estudiantes()
    elif opcion == "3":
        buscar_estudiante()
    elif opcion == "4":
        eliminar_estudiante()
    elif opcion == "5":
        print("Programa finalizado.")
        break
    else: 
        print("Opcion invalida.\n")    

 


