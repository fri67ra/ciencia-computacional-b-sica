a_1 = 3**(1/2)  # primer término de la sucesión
print (f"El primer término de la sucesión es: {a_1}") # imprime el primer término de la sucesión
razon = 1/(2**(1/2)) # razón entre el segundo término y el primero o todos los terminos consecutivos
 
suma_de_10_numeros = a_1*(razon**10-1)/(razon-1) # fórmula de la suma de los primeros n términos de una progresión geométrica
    
print (f"la suma del conteo hasta el termino 10 es: {suma_de_10_numeros}") # imprime la suma de los primeros 10 términos de la sucesión
print (f" la razón entre el segundo término y el primero es: {razon}") # imprime la razón entre el segundo término y el primero
