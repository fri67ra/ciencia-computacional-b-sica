x = int(input("ingresa un numero: "))
if x % 3 == 0 and x % 5 == 0:
    print(f"{x} es múltiplo de 3 y 5")
elif x % 3 == 0:
    print(f"{x} es múltiplo de 3")
elif x % 5 == 0:
    print(f"{x} es múltiplo de 5")
else:
    print(f"{x} no es múltiplo de 3 ni de 5")