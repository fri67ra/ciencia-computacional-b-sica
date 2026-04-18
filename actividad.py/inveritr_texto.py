def invertir_texto(texto):
    return texto[::-1]

texto = input("Ingresa un texto para invertirlo: ")
texto_invertido = invertir_texto(texto)
print(f"El texto invertido es: {texto_invertido}")