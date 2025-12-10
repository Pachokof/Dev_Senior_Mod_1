# Programa para determinar el mayor y el menor de tres números

# Entrada de datos
num1 = float(input("Ingresa el primer número a calcular: "))
num2 = float(input("Ingresa el segundo número a calcular: "))
num3 = float(input("Ingresa el tercer número a calcular: "))

# Determinar el número mayor
if num1 >= num2 and num1 >= num3:
    mayor = num1
elif num2 >= num1 and num2 >= num3:
    mayor = num2
else:
    mayor = num3

# Determinar el número menor
if num1 <= num2 and num1 <= num3:
    menor = num1
elif num2 <= num1 and num2 <= num3:
    menor = num2
else:
    menor = num3

# Resultados
print(f"\nEl número mayor es: {mayor}")
print(f"El número menor es: {menor}")
