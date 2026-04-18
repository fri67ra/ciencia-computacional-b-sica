x = float (input ("ingresa un numero: "))
y = float (input ("ingresa otro numero: "))
if x > y:
    print (f"{y} < {x}")
elif y > x:
    print (f"{y} > {x}")
    
else:
    print (f"{y} = {x}")