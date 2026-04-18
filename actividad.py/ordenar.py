def ordenar_lista(lista):
    """Ordena una lista de números de menor a mayor."""
    for i in range(len(lista)):  # va a pasar por la cantidad de elementos de la lista
        for j in range(i + 1, len(lista)): # va a comparar y reducir la cantidad de elementos a comparar
            if lista[i] > lista[j]: # si el elemento actual es mayor que el siguiente, se intercambian
                # Intercambiar elementos
                lista[i], lista[j] = lista[j], lista[i] # se asigna el valor o cambian de lista[j] a lista[i] y el valor de lista[i] a lista[j]
    return lista # se devuelve la lista ordenada

numeros = [2, 9, 1, 5, 6] #la lista V:
print(f"Lista original:{numeros}") # imprimir la lista principal que esta sin ordenar
numeros_ordenados = ordenar_lista(numeros) # llamar funcio para ordenar la anterior variable 
print(f"Lista ordenada:{numeros_ordenados}") # lista ordenada, se imprime y listo :3