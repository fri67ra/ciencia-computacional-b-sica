suma = 0

def dato_usuario():
    while True:
        try:
            numero = float(input("Ingresa un número positivo, uno negativo cierra suma: "))
            return numero
        except ValueError:
            print("No válido. Por favor ingresa un número.")

while True:
    numero = dato_usuario()
    if numero < 0:
        break
    suma += numero

print("La suma total es:", suma)







