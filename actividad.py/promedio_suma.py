# --- Funciones definidas al inicio ---
def pedir_lista():
    while True:
        try:
            lista = input("Ingresa una lista de números separados por comas: ")
            lista_numeros = [int(num.strip()) for num in lista.split(",")]
            return lista_numeros
        except ValueError:
            print("Por favor, ingresa solo números separados por comas.")

def calcular_promedio(lista):
    return sum(lista) / len(lista)

def calcular_suma(lista):
    return sum(lista)


print("¡Bienvenido al programa de cálculo de promedio y suma!")

numeros = pedir_lista()  

while True:
    promedio_o_suma = input("¿Quieres calcular el promedio o la suma? (escribe 'promedio' o 'suma'): ").lower()
    if promedio_o_suma in ["promedio", "suma"]:
        break
    else:
        print("Opción no válida, por favor escribe 'promedio' o 'suma'.")

if promedio_o_suma == "promedio":
    print(f"El promedio de los números es: {calcular_promedio(numeros)}")
elif promedio_o_suma == "suma":
    print(f"La suma de los números es: {calcular_suma(numeros)}")
