a_1 = 51.2 # primer término de la sucesión
a_2 = 40.96 # segundo término de la sucesión
razon = (a_2 /a_1) # razón entre el segundo término y el primero o todos los terminos consecutivos
print (f"La razón es: {razon}") # imprime la razón entre el segundo término y el primero
a_n = "a_1 * (razon ** (n - 1)) = 51.2 * (0.8 ** (n - 1))" # fórmula del término n-ésimo de una progresión geométrica
print (f"El término n-ésimo de la sucesión es: {a_n}") # imprime la fórmula del término n-ésimo de la sucesión
a_5 = a_1 * (razon ** (5 - 1)) # calcula el quinto término de la sucesión usando la fórmula del término n-ésimo
print (f"El quinto término de la sucesión es: {a_5}") # imprime el quinto término de la sucesión