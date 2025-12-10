# Programa que determina si un número entero positivo es un número perfecto

n = int(input("Ingresa un número entero positivo: "))

if n > 0:
    suma_divisores = 0

    # Recorremos todos los números desde 1 hasta n-1
    for i in range(1, n):
        if n % i == 0:   # Si i es divisor propio
            suma_divisores += i

    # Verificamos si la suma de divisores propios es igual al número
    if suma_divisores == n:
        print(f"{n} es un número PERFECTO.")
    else:
        print(f"{n} NO es un número perfecto.")
else:
    print("Debes ingresar un número entero positivo.")
