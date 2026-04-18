#pedir lista al usario
def pedir_lista():
    while True:
        try:
            lista = input("Ingresa una lista de números separados por comas o-o: ")
            lista_numeros = [int(num.strip()) for num in lista.split(",")]
            return lista_numeros
        except ValueError:
            print("Por favor, ingresa solo números separados por comas.")
            

def posicion_numero(lista):
    while True:
        try:
            numero = int(input("Ingresa un número para verificar si está en la lista: "))
            if numero in lista:
                posicion = lista.index(numero)
                return f"El número {numero} está en la posición {posicion} de la lista."
            else:
                return "El número no está en la lista."
        except ValueError:
            print("Por favor, ingresa un número válido.")
def invertir_lista(lista):
    return lista[::-1]  # Devuelve la lista invertida

# llamar las funciones correctamente
mi_lista = pedir_lista()
print(f"Tu lista es: {mi_lista}")
print(posicion_numero(mi_lista))
print(f"La lista invertida es: {invertir_lista(mi_lista)}")