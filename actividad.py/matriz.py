matriz = [[1, 2, 3], 
          [4, 5, 6],  # matriz de 3 filas y 3 columnas
          [7, 8, 9]]
def diagonal_principal(matriz):
    diagonal = []
    for i in range(len(matriz)):
        diagonal.append(matriz[i][i])  # Agrega el elemento de la diagonal a la lista que se va a retornar
    return diagonal
print (f"Esta es tu matriz: {matriz}")
print (f"Diagonal principal: {diagonal_principal(matriz)}")