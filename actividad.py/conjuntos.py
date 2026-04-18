conjunto_a = {1, 2, 3, 4, 5} # Definimos el conjunto A

relacion = {(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)}  # Relación de pares (a, a) para cada elemento de A
def reflexivilidad (conjunto_a, relacion):
    
    es_reflexiva = all((a, a) in relacion for a in conjunto_a) # Verifica que cada elemento a en el conjunto A tenga el par (a, a) en la relación
    return f"¿Es reflexiva? {es_reflexiva}"  # → True 
# Relación: pares (a, a) para cada elemento
def antisimetria(relacion): # Verifica que no existan pares (a, b) y (b, a) con a ≠ b
    for (a, b) in relacion:
        if a != b:                        # si no son el mismo elemento
            if (b, a) in relacion:        # ¿existe el par al revés?
                return False              # rompe la antisimetría
    return f"¿Es antisimétrica? {True}"  # → True 
def transitividad(relacion): # verifica que si (a, b) y (b, c) están en la relación, entonces (a, c) también debe estarlo
    for (a, b) in relacion:
        for (c, d) in relacion:
            if b == c:                    # si el segundo elemento de un par es el primero de otro
                if (a, d) not in relacion:  # ¿existe el par (a, d)?
                    return False          # rompe la transitividad
    return f"¿Es transitiva? {True}"  # → True 

print (antisimetria(relacion)) # imprimir funcion antisimetria
print (reflexivilidad(conjunto_a, relacion)) # imprimir funcion reflexivilidad
print (transitividad(relacion)) # imprimir funcion transitividad

if  reflexivilidad(conjunto_a, relacion) and transitividad(relacion) and antisimetria(relacion): # si las tres funciones son verdaderas, entonces es un orden parcial
        print ("La relación es un orden parcial.") # imprimir que es un orden parcial
else:   
     print ("La relación no es un orden parcial.") # si no imprimir que no lo es 



