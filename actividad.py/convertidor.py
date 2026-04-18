def convertidor_de_temperatura():
    while True:
        try:
            ingresa_un_valor= float(input("Ingresa una temperatura en números : "))
            break
        except ValueError:
            print("Eso no es un número válido, intenta de nuevo con un número.")
    while True:
        que_quieres = input(
            "¿A qué quieres convertir?\n"
            "  F → Celsius a Fahrenheit\n"
            "  C → Fahrenheit a Celsius\n"
            "Ingresa F, K, C o I: "
        ).upper()

        if que_quieres == "F":
            fahrenheit = (ingresa_un_valor * 9/5) + 32
            return f"{ingresa_un_valor}°C son {fahrenheit}°F"
        
            return f"{ingresa_un_valor}°C son {kelvin}°K"
        elif que_quieres == "C":
            celsius_desde_fahrenheit = (ingresa_un_valor - 32) * 5/9
            return f"{ingresa_un_valor}°F son {celsius_desde_fahrenheit}°C"
        else:
            print("Opción no válida, ingresa F o C")  # vuelve a preguntar
while True:
    try:        
        hola = int (input("¿Quieres convertir una temperatura? 1. Sí, 2. No: "))
        if hola == 1:
            print(convertidor_de_temperatura())
        elif hola == 2:
            print("¡Gracias por usar el convertidor! ¡Hasta luego!")
            
    except ValueError:
        print("Entrada no válida, por favor ingresa un número.")
    cubo = int (input("Ingresa un número de un cubo para calcular su volumen: "))
    volumen_del_cubo = lambda cubo: cubo ** 3
    print(f"El volumen del cubo es: {volumen_del_cubo(cubo)}")
