# Programa que muestra los números del 1 al 100
# y cuenta cuántos son múltiplos de 3

contador_multiplos = 0

for i in range(1, 101):
    print(i)
    if i % 3 == 0:
        contador_multiplos += 1

print(f"\nCantidad de números múltiplos de 3: {contador_multiplos}")
