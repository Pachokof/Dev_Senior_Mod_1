# Programa que calcula la media aritmética de una cantidad desconocida de números

suma = 0
contador = 0

print("Ingresa números para calcular la media. Ingresa 0 para terminar.")

while True:
    num = float(input("Ingresa un número: "))

    if num == 0:
        break  # Condición de salida, sin incluir el 0 en el cálculo

    suma += num
    contador += 1

# Validación por si el usuario ingresa 0 como primer valor
if contador == 0:
    print("No ingresaste ningún número válido para calcular la media.")
else:
    media = suma / contador
    print(f"La media aritmética es: {media}")
