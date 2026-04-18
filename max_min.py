def max (lista):
    if not lista:
        return "No hay lista"  # Retorna None si la lista está vacía
    maximo = lista[0]  # Inicializa el máximo con el primer elemento de la lista
    for numero in lista:
        if numero > maximo:
            maximo = numero  # Actualiza el máximo si se encuentra un número mayor
    return maximo
def min (lista):
    if not lista:
        return "No hay lista"  # Retorna None si la lista está vacía
    minimo = lista[0]  # Inicializa el mínimo con el primer elemento de la lista
    for numero in lista:
        if numero < minimo:
            minimo = numero  # Actualiza el mínimo si se encuentra un número menor
    return minimo
# Ejemplo de uso
numeros = [100, 20, 40, 45, 38, 30, 10, 5]
print(f"Lista de números: {numeros}")
print(f"Máximo: {max(numeros)}")
print(f"Mínimo: {min(numeros)}")