def factores_primos():
    a = int(input("Coloca un número: "))
    n = a
    factores = []
    divisor = 2

    while n > 1:
        while n % divisor == 0:
            factores.append(divisor)
            n = n // divisor
        divisor += 1

    print(f"Los factores primos de {a} son: {factores}")

factores_primos()