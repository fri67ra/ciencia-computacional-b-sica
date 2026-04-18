matriz = [[1,2,3],
          [5,0,7],
          [8,9,4]]

import numpy as np  
matriz_np = np.array(matriz)  # Convertimos la lista de listas a un array de NumPy
matriz_rotada = np.rot90(matriz_np)  # Rotamos la matriz

print(f"Esta es tu matriz: {matriz_np}")
print(f"Esta es tu matriz rotada 90 grados en sentido antihorario: \n{matriz_rotada}")