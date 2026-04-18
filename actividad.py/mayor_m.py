def mayor_matiz (matriz):
    mayor = matriz[0][0]  # Inicializa el mayor con el primer elemento de la matriz
    for fila in matriz:
        for numero in fila:
            if numero > mayor:
                mayor = numero  # Actualiza el mayor si se encuentra un número mayor
    return mayor
matriz = [[1, 2, 3], 
          [4, 5, 6] ]
print (f"Esta es tu matriz: {matriz}")
print (f"El número mayor en la matriz es: {mayor_matiz(matriz)}")