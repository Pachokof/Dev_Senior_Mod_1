# Programa para mostrar la tabla de multiplicar de un número

# Entrada del usuario
numero = int(input("Ingresa un número entero: "))

# Generar la tabla de multiplicar del 1 al 10
print(f"\nTabla de multiplicar del {numero}:\n")
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
