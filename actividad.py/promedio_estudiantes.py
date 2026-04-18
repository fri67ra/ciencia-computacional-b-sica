def pedir_notas_estudiante(nombre): # Función para pedir las notas de un estudiante específico
    while True:
        try:
            entrada = input(f"Ingresa las 4 notas de {nombre} separadas por comas: ") # Solicitar al usuario que ingrese las notas separadas por comas
            notas = [float(num.strip()) for num in entrada.split(",")] # Convertir la entrada en una lista de números flotantes, eliminando espacios adicionales

            if len(notas) != 4: # Verificar que se hayan ingresado exactamente 4 notas
                print("Debes ingresar exactamente 4 notas.") # Si no se ingresan 4 notas, mostrar un mensaje de error y pedir nuevamente
                continue # Continuar el ciclo para pedir las notas nuevamente

            if any(nota < 0 or nota > 5 for nota in notas): # Verificar que todas las notas estén entre 0 y 5
                print("Las notas deben estar entre 0 y 5. Intenta de nuevo.") # Si alguna nota no está en el rango permitido, mostrar un mensaje de error y pedir nuevamente
                continue

            return notas

        except ValueError:
            print("Por favor, ingresa solo números separados por comas.") # Si la conversión a número falla, mostrar un mensaje de error y pedir nuevamente


def calcular_promedio(lista): # Función para calcular el promedio de una lista de números
    return sum(lista) / len(lista)



estudiantes = ["Estudiante 1", "Estudiante 2", "Estudiante 3", "Estudiante 4", "Estudiante 5"] # Lista de nombres de estudiantes para los cuales se ingresarán las notas
matriz = []  # aquí guardaremos las notas de cada estudiante

print("Sistema de calificaciones\n")

for nombre in estudiantes: # Para cada estudiante en la lista.
    notas = pedir_notas_estudiante(nombre) # Llamar a la función para pedir las notas del estudiante actual
    promedio = calcular_promedio(notas) # Calcular el promedio de las notas del estudiante
    matriz.append({ # Agregar un diccionario con el nombre, las notas y el promedio del estudiante a la matriz
        "nombre": nombre,
        "notas": notas,
        "promedio": promedio
    })


print("\nReporte de promedios")
print(f"{'Estudiante':<15} {'Eval 1':>6} {'Eval 2':>6} {'Eval 3':>6} {'Eval 4':>6} {'Promedio':>10}") # ajustes para alinear columnas
print("-" * 55) # línea de separación

for e in matriz: # imprimir cada estudiante con sus notas y promedio
    notas_str = "  ".join(f"{n:>6.1f}" for n in e["notas"]) # formatear las notas para que se alineen a la derecha con un decimal
    print(f"{e['nombre']:<15} {notas_str}  {e['promedio']:>8.2f}") # el promedio también se alinea a la derecha con dos decimales

promedio_general = calcular_promedio([e["promedio"] for e in matriz]) # calcular el promedio general de la clase usando los promedios individuales de cada estudiante
print(f"\nPromedio general de la clase: {promedio_general:.2f}") # imprimir el promedio general con dos decimales
Estudiantes_aprobados = [e for e in matriz if e["promedio"] >= 3.0] # Crear una lista de estudiantes aprobados (promedio >= 3.0)
print(f"\nNúmero de estudiantes aprobados: {len(Estudiantes_aprobados)}") # Imprimir el número de estudiantes aprobados