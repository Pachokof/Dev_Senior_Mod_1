# Programa para determinar si tres números pueden formar un triángulo
# y clasificar su tipo

# Entrada de datos
a = float(input("Ingresa el primer lado: "))
b = float(input("Ingresa el segundo lado: "))
c = float(input("Ingresa el tercer lado: "))

# Primero: validar si pueden formar un triángulo
if a + b > c and a + c > b and b + c > a:
    print("\nSí pueden formar un triángulo.")

    # Clasificación del triángulo
    if a == b == c:
        print("Tipo de triángulo: Equilátero")
    elif a == b or a == c or b == c:
        print("Tipo de triángulo: Isósceles")
    else:
        print("Tipo de triángulo: Escaleno")
else:
    print("\nNo pueden formar un triángulo.")
