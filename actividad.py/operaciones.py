
sumatoria = 0
restar = 0
multiplicar = 1
dividir = 1
exponencial = 1
modulo = 1

for i in range(4, 54):
    sumatoria = sumatoria + i          # acumula suma
    restar = restar - i               # acumula resta
    multiplicar = multiplicar * i     
    dividir = dividir / i     
    exponencial = exponencial ** i
    modulo = modulo % i

print(f"la sumatoria es: {sumatoria}")
print(f"la resta es: {restar}")
print(f"la multiplicacion es: {multiplicar}")
print(f"la division es: {dividir}")
print(f"la exponenciacion es: {exponencial}")
print(f"el modulo es: {modulo}")
