import random

numero = random.randint(0, 99)
intentos = 0
max_intentos = 6 
def adivina_el_numero():
    print("Estoy pensando en un número del 0 al 99, ¡adivina cuál es!")
    while intentos < max_intentos:
        adivina = int(input("Ingresa tu adivinanza: "))
        intentos += 1

        if adivina == numero:
            print(f"¡Correcto! Adivinaste en {intentos} intento(s).")
            break
        elif adivina < numero:
            print("Tu número es muy bajo, intenta de nuevo.")
        else:
            print("Tu número es muy alto, intenta de nuevo.")

        restantes = max_intentos - intentos
        if restantes > 0:
            print(f"Te quedan {restantes} intento(s).")
        else:
            print(f"¡Se acabaron los intentos! El número era: {numero}")
    

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
    

while True:
    try:
     ingresa_juego = int (input ("¿Qué quieres jugar? 1. Adivina el número, 2. Factorial, 3. Salir: "))
     if ingresa_juego == 1:
            adivina_el_numero()
     elif ingresa_juego == 2:
            num = int(input("Ingresa un número para calcular su factorial: "))
            print(f"El factorial de {num} es {factorial(num)}.")
     elif ingresa_juego == 3:
            print("¡Gracias por jugar! ¡Hasta luego!")
            break
     else:
            print("Opción no válida, por favor elige 1, 2 o 3.")
    except ValueError:
        print("Entrada no válida, por favor ingresa un número.")