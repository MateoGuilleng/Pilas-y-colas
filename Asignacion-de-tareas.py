class Tarea:
    def __init__(self, id_tarea, nombre, tiempo):
        self.id = id_tarea
        self.nombre = nombre
        self.tiempo = tiempo

class GestorTareas:
    def __init__(self):
        self.tareas = []
        self.contador_id = 1

    def alta_tarea(self):
        print("\n--- Alta de Tarea ---")
        nombre = input("Introduce el nombre de la tarea: ").strip()
        if not nombre:
            print("❌ El nombre de la tarea no puede estar vacío.")
            return
            
        while True:
            try:
                tiempo = float(input("Introduce el tiempo de ejecución (t > 0): "))
                if tiempo <= 0:
                    print("El tiempo debe ser mayor que cero.")
                    continue
                break
            except ValueError:
                print("Por favor, introduce un número válido.")
        
        nueva_tarea = Tarea(self.contador_id, nombre, tiempo)
        self.tareas.append(nueva_tarea)
        print(f"✔️ Tarea '{nombre}' añadida con ID {self.contador_id}.")
        self.contador_id += 1

    def eliminar_tarea(self):
        print("\n--- Eliminar Tarea ---")
        if not self.tareas:
            print("No hay tareas registradas.")
            return
        
        try:
            id_eliminar = int(input("Introduce el ID de la tarea a eliminar: "))
            for tarea in self.tareas:
                if tarea.id == id_eliminar:
                    self.tareas.remove(tarea)
                    print(f"❌ Tarea con ID {id_eliminar} eliminada correctamente.")
                    return
            print("No se encontró ninguna tarea con ese ID.")
        except ValueError:
            print("ID no válido. Debe ser un número entero.")

    def mostrar_tareas(self):
        print("\n--- Lista de Tareas Actuales ---")
        if not self.tareas:
            print("No hay tareas en la lista.")
            return
        
        # Formateo de columnas con texto nativo de Python
        print(f"{'ID':<5} | {'Nombre de la Tarea':<25} | {'Tiempo (t)':<10}")
        print("-" * 46)
        for t in self.tareas:
            print(f"{t.id:<5} | {t.nombre:<25} | {t.tiempo:<10.2f}")

    def procesar_planificacion(self):
        print("\n--- Proceso de Planificación (Minimizar Tiempo Medio) ---")
        if not self.tareas:
            print("No hay tareas para procesar.")
            return

        # Estrategia Greedy: Ordenar de menor a mayor tiempo
        tareas_ordenadas = sorted(self.tareas, key=lambda x: x.tiempo)
        n = len(tareas_ordenadas)
        
        print(f"Planificando {n} tareas en {n} procesadores asignados en paralelo.\n")
        print(f"{'Orden':<6} | {'ID':<5} | {'Tarea':<25} | {'Procesador':<12} | {'Tiempo Fin':<10}")
        print("-" * 67)
        
        tiempo_total_finalizacion = 0
        
        # Al tener n procesadores para n tareas, cada tarea se ejecuta en su propio procesador.
        # El tiempo de finalización de cada una es su propio tiempo de ejecución 't'.
        for i, tarea in enumerate(tareas_ordenadas, start=1):
            tiempo_fin = tarea.tiempo
            tiempo_total_finalizacion += tiempo_fin
            print(f"{i:<6} | {tarea.id:<5} | {tarea.nombre:<25} | {f'Proc {i}':<12} | {tiempo_fin:<10.2f}")
        
        tiempo_medio = tiempo_total_finalizacion / n
        print("-" * 67)
        print(f"⏱️ Tiempo medio de finalización óptimo: {tiempo_medio:.2f}")


def menu():
    gestor = GestorTareas()
    
    # Tareas iniciales precargadas para probar el sistema de inmediato
    gestor.tareas.append(Tarea(gestor.contador_id, "Optimizar Base de Datos", 15.0)); gestor.contador_id += 1
    gestor.tareas.append(Tarea(gestor.contador_id, "Compilar código", 5.0)); gestor.contador_id += 1
    gestor.tareas.append(Tarea(gestor.contador_id, "Renderizar video", 30.0)); gestor.contador_id += 1

    while True:
        print("\n=================================")
        print("  SISTEMA DE ASIGNACIÓN DE TAREAS ")
        print("=================================")
        print("1. Dar de alta una tarea")
        print("2. Eliminar una tarea")
        print("3. Mostrar tareas")
        print("4. Procesar y optimizar planificación")
        print("5. Salir")
        
        opcion = input("Selecciona una opción (1-5): ").strip()
        
        if opcion == "1":
            gestor.alta_tarea()
        elif opcion == "2":
            gestor.eliminar_tarea()
        elif opcion == "3":
            gestor.mostrar_tareas()
        elif opcion == "4":
            gestor.procesar_planificacion()
        elif opcion == "5":
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")

if __name__ == "__main__":
    menu()