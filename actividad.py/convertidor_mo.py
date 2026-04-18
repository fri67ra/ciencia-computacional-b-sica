"convertir monedas de dolar a euro y viceversa"
def convertidor_de_monedas():
    while True: 
        try:
            ingresa_un_valor= float(input("Ingresa una cantidad en números : "))  #ingresa el valor 
            if ingresa_un_valor < 0: #si el valor es negativo, vuelve a preguntar
                print("Por favor, ingresa un número positivo.")
                continue
            break   
        except ValueError:
            print("Eso no es un número válido, intenta de nuevo con un número.") # Por si la caga el usuario y no ingresa un número.
           
    while True:
        que_quieres = input(  #que conversion hacer 
            "¿A qué quieres convertir?\n"
            "  D → Euro a Dólar\n"
            "  E → Dólar a Euro\n"
            "Ingresa D o E: "  
        ).upper()

        if que_quieres == "D": #dada la opción, hace la conversión 
            dolar = ingresa_un_valor * 1.10
            return f"{ingresa_un_valor}€ son {dolar}$"
        elif que_quieres == "E":
            euro = ingresa_un_valor / 1.10
            return f"{ingresa_un_valor}$ son {euro}€"
        else:
            print("Opción no válida, ingresa D o E ")  # vuelve a preguntar
print("Bienvenido al convertidor de monedas, este programa convierte entre dólares y euros.")
print(convertidor_de_monedas())