# Programa para sumar los números pares desde 1 hasta un número dado

# Entrada del usuario
numero = int(input("Ingresa un número entero: "))

suma_pares = 0

for i in range(1, numero + 1):
    if i % 2 == 0:   # Verifica si es par
        suma_pares += i

print(f"\nLa suma de los números pares desde 1 hasta {numero} es: {suma_pares}")
