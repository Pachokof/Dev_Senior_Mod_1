# Programa para determinar si un número es primo

# Entrada del usuario
numero = int(input("Ingresa un número entero positivo: "))

# Validación básica
if numero <= 1:
    print("El número no es primo.")
else:
    es_primo = True  # Suponemos que es primo hasta demostrar lo contrario

    # Verificamos divisores desde 2 hasta la raíz cuadrada del número
    for i in range(2, int(numero**0.5) + 1):
        if numero % i == 0:
            es_primo = False
            break

    # Resultado
    if es_primo:
        print("El número es primo.")
    else:
        print("El número no es primo.")
