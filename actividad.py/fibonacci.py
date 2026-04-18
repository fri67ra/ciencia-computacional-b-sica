
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
def suma_decimo_terminos_fibonacci(fibonacci):
    suma = 0
    for i in range(1, 11):
        suma += fibonacci(i)
    return suma

print(f"La suma de los primeros 10 términos empezando desde 1 y no 0 de la sucesión de Fibonacci es: {suma_decimo_terminos_fibonacci(fibonacci)}")
print("¡Gracias por usar el programa de Fibonacci! ¡Hasta luego!")