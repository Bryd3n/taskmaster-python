def mostrar_menu():
    print("\n--- GESTOR DE TAREAS ---")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Salir")

def agregar_tarea(tareas):
    tarea = input("Escribe la tarea: ")
    tareas.append(tarea)
    print("¡Tarea guardada!")

def main():
    tareas = []
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")
        
        if opcion == "1":
            agregar_tarea(tareas)
        elif opcion == "2":
            print("\nTu lista:")
            for i, t in enumerate(tareas):
                print(f"{i+1}. {t}")
        elif opcion == "3":
            break

if __name__ == "__main__":
    main()