# Programa para calcular el MCM de dos números usando sumas sucesivas

a = int(input("Ingresa el primer número entero positivo: "))
b = int(input("Ingresa el segundo número entero positivo: "))

if a > 0 and b > 0:
    # Variables auxiliares que guardan los valores iniciales
    x = a
    y = b

    # Sumas sucesivas
    while x != y:
        if x < y:
            x += a   # Se suma el primer número a sí mismo
        else:
            y += b   # Se suma el segundo número a sí mismo

    # Cuando x == y, ese valor es el MCM
    print(f"El MCM de {a} y {b} es: {x}")

else:
    print("Debes ingresar únicamente números enteros positivos.")
