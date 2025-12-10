# Programa para calcular el factorial de un número n

n = int(input("Ingresa un número entero positivo: "))

factorial = 1  # Acumulador

for i in range(1, n + 1):
    factorial *= i  # Multiplicación acumulativa

print(f"El factorial de {n} es: {factorial}")
