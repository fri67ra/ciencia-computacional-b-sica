print ("Hola, este programa te mostrara si aplicas para un descuento o no, solo responde las preguntas y listo :D") #Bienvenida 
def verificar_descuento():
    tarifa = 5000  # Tarifa base
    while True: # Bucle para validar la entrada del usuario
        try:
            edad = int(input("Ingresa tu edad: "))
            eres_estudiante = input("¿Eres estudiante? (si/no): ").strip().lower() # Validar si el usuario es estudiante o no
        except ValueError: 
            print ("INGRESA SOLO SI O NO")
            if edad < 0:
                print("Por favor, ingresa una edad válida 7-7.") 
                continue
            elif edad >= 150:
                print("Venga, no es posible ser un fosil viviente o-o.")
                continue
            break
        except ValueError:
            print("Eso no es un número válido, intenta de nuevo con un número >>:v.")
    if edad >= 65: #codigo para verificar si el usuario es mayor de edad o estudiante y aplicar el descuento correspondiente
        descuento = 0.3*tarifa
        return f"¡Felicidades! Aplicas para un descuento :D Tu tarifa con descuento es: {tarifa - descuento} pesos."
    elif eres_estudiante == "si":
        descuento = 0.2*tarifa
        return f"¡Felicidades! Aplicas para un descuento :D Tu tarifa con descuento es: {tarifa - descuento} pesos."
    elif edad >=65 and eres_estudiante == "si":
        descuento = 0.3*tarifa
        return f"¡Felicidades! Aplicas para un descuento :D Tu tarifa con descuento es: {tarifa - descuento} pesos."
    else:
        return "Lo siento, no aplicas para un descuento :/"

print(verificar_descuento()) # llamada a la función para mostrar el resultado al usuario