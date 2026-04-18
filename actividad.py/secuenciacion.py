print ("bienvenido al programa de secuenciación") #bienvenida al programa
nombre = input("ingresa tu nombre: ") #segunda parte del programa, pide el nombre del usuario
print(f"Hola {nombre}, gracias por usar el programa.") #saludo personalizado, usando el nombre del usuario


while True: # bucle para asegurarse de que el usuario ingresa una edad válida
    try:
        edad = int(input("ingresa tu edad: "))  #pide la edad del usuario, y la convierte a un número entero
    except ValueError:
        print("Por favor, ingresa un número válido.") #si el usuario ingresa algo que no es un número, le pide que ingrese un número válido
        continue

    if edad < 0:
        print("Por favor, ingresa una edad válida 7-7.") #si el usuario ingresa una edad negativa, le pide que ingrese una edad válida
    elif edad >= 150:
        print("Venga, no es posible ser un fosil viviente o-o.")
    else:
        print(f"Tu edad es {edad} años {nombre}.")
    break

if edad >= 18: #si el usuario es mayor de edad, le dice que es mayor de edad, si no, le dice que es menor de edad
    print(f"Eres mayor de edad.{nombre} que alegria :/")
else:
    print(f"Eres menor de edad. sigue disfrutando {nombre}, se feliz")
    print("Gracias por usar el programa de secuenciación, adiós :D")