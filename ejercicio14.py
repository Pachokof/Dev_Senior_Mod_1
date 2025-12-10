# Programa para mostrar los primeros n términos de la serie de Fibonacci

# Entrada del usuario
n = int(input("Ingresa la cantidad de términos que deseas ver: "))

# Primeros dos términos de Fibonacci
a = 0
b = 1

print("\nSerie de Fibonacci:")

if n <= 0:
    print("Debes ingresar un número entero positivo.")
elif n == 1:
    print(a)
else:
    # Mostrar los dos primeros términos
    print(a)
    print(b)

    # Generar los siguientes términos
    for i in range(3, n + 1):
        siguiente = a + b
        print(siguiente)
        a = b
        b = siguiente

