# Programa que muestra los números del 1 al n indicando si son pares o impares

n = int(input("Ingresa un número entero positivo: "))

if n > 0:
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(f"{i} es PAR")
        else:
            print(f"{i} es IMPAR")
else:
    print("Debes ingresar un número entero POSITIVO.")
