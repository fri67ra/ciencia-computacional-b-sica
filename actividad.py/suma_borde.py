matriz = [[1,2,3],
          [5,0,7],
          [8,9,4]]
def suma_borde(matriz):
    suma = 0
    filas = len(matriz)
    columnas = len(matriz[0])
    
    for i in range(filas):
        for j in range(columnas):
            if i == 0 or i == filas - 1 or j == 0 or j == columnas - 1:
                suma += matriz[i][j]  # Suma los elementos del borde
    return suma

print (f"Esta es tu matriz: {matriz}")
print (f"La suma de los elementos del borde es: {suma_borde(matriz)}")

import numpy as np

matriz = np.array([[1,2,3],
                    [5,0,7],
                    [8,9,4]])  # matriz

m, n = matriz.shape  # shape reemplaza al len() que usábamos antes

mascara = np.zeros((m, n), dtype=bool)
mascara[0, :]    = True   # primera fila
mascara[-1, :]   = True   # última fila
mascara[:, 0]    = True   # primera columna
mascara[:, -1]   = True   # última columna

suma = matriz[mascara].sum()
print(suma)  