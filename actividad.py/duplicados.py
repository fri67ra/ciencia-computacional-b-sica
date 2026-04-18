
def pedir_lista():
    while True:
        try:
            lista = input("Ingresa una lista de números separados por comas o-o: ")
            lista_numeros = [int(num.strip()) for num in lista.split(",")]
            return lista_numeros
        except ValueError:
            print("Por favor, ingresa solo números separados por comas.")

def encontrar_duplicados(lista): # definir funcion para encontrar o determinar si tiene duplicados
    for i in range(len(lista)): # va a pasar por la cantidad de elementos de la lista
        for k in range (i + 1, len(lista)): # comparar los elementos de la lista uno por uno
            if  i != k and lista[i] == lista[k]: # si los elementos son iguales y si estan en diferentes posiciones, entonces hay un duplicado
                return True
    return False
numeros =  pedir_lista() 
print (f"ESta es tu lista: {numeros}")
if encontrar_duplicados(numeros) == True: # si hay duplicados se ejecuta el if, sino, se ejecuta el else
    print(f"La lista contiene números duplicados: {numeros}")
    eliminar_duplicados = list(set(numeros)) # eliminar los duplicados usando set, que no permite elementos repetidos, y luego convertirlo de nuevo a lista
    print(f"Lista sin duplicados: {eliminar_duplicados}")
else:
    print(f"La lista no contiene números duplicados: {numeros}")