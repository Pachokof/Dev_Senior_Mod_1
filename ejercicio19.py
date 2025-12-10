# Programa que simula un contador regresivo desde n hasta 0

n = int(input("Ingresa un número para iniciar el conteo regresivo: "))

# Ciclo regresivo
while n >= 0:
    print(n)
    n -= 1  # Decremento controlado

print("¡Despegue!")
