matriz_1 = [[1, 2],
             [3, 4 ]]
matriz_2 = [[6, 7], 
             [9, 10]]
def multiplicacion_matriz(matriz_1, matriz_2):
    resultado = [[0 for _ in range(len(matriz_2[0]))] for _ in range(len(matriz_1))]
    
    for i in range(len(matriz_1)):
        for j in range(len(matriz_2[0])):
            for k in range(len(matriz_2)):
                resultado[i][j] += matriz_1[i][k] * matriz_2[k][j]
    
    return resultado

print (f"tu matriz 1 {matriz_1}")
print (f"tu matriz 2 {matriz_2}")
print (f"El resultado de la multiplicación de las matrices es: {multiplicacion_matriz(matriz_1, matriz_2)}")