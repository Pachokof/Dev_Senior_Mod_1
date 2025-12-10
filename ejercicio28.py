# Programa que genera un triángulo numérico según el valor ingresado

n = int(input("Ingresa un número entero positivo: "))

if n > 0:
    for i in range(1, n + 1):      # Controla las líneas
        for j in range(i):         # Repite el número i tantas veces como indica la línea
            print(i, end="")       
        print()                    # Salto de línea después de cada fila
else:
    print("Debes ingresar un número entero positivo.")

