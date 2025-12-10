# Programa que determina cuántos dígitos tiene un número entero

numero = int(input("Ingresa un número entero: "))

# Manejo del caso de número negativo
num = abs(numero)

# Caso especial cuando el número es 0
if num == 0:
    print("El número tiene 1 dígito.")
else:
    contador = 0

    # Ciclo que divide entre 10 hasta llegar a 0
    while num > 0:
        num //= 10     # División entera para eliminar el último dígito
        contador += 1  # Acumulador de dígitos

    print(f"El número tiene {contador} dígitos.")
