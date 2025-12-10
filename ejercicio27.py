# Programa que calcula el MCD de dos números enteros positivos mediante el algoritmo de Euclides (restas sucesivas)

a = int(input("Ingresa el primer número entero positivo: "))
b = int(input("Ingresa el segundo número entero positivo: "))

if a > 0 and b > 0:

    x = a
    y = b

    # Algoritmo de Euclides por restas
    while x != y:
        if x > y:
            x -= y   # Se resta el menor del mayor
        else:
            y -= x

    # Cuando x == y, ese valor es el MCD
    print(f"El MCD de {a} y {b} es: {x}")

else:
    print("Debes ingresar únicamente números enteros positivos.")

