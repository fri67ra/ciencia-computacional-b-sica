
def lema_division (cociente, residuo):
    a = float (input ("ingresa el número dividiendo:  "))
    b = float (input("ingresa el divisor:  "))
    print (f"este es el dividiendo {a} y este es el divisor{b}")
    residuo = a % b
    cociente = int(a / b)
    lema = "b(divisor)*cociente + residuo"
    resultado_de_lema = b*cociente + residuo
    return print (f"este es el residuo {residuo}, este es el cociente {cociente} \ny este es el lema de euclides {lema} = {resultado_de_lema}")

residuo = []
cociente = []
print (lema_division(cociente, residuo))
    

