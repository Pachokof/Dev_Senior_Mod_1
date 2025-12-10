# Programa para verificar si un número es múltiplo exacto de otro

num1 = int(input("Ingresa el primer número (divisor): "))
num2 = int(input("Ingresa el segundo número (dividendo): "))

# Verificamos si num2 es múltiplo exacto de num1
resto = num2 % num1

if resto == 0:
    print(f"{num2} ES múltiplo exacto de {num1}.")
else:
    faltan = num1 - resto
    print(f"{num2} NO es múltiplo exacto de {num1}.")
    print(f"Faltan {faltan} unidades para que lo sea.")
