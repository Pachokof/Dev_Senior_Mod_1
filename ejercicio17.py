# Programa para calcular la potencia de un número sin usar **

# Entradas del usuario
base = float(input("Ingresa la base: "))
exponente = int(input("Ingresa el exponente: "))

resultado = 1  # Acumulador inicial

# Caso especial: exponente negativo
if exponente < 0:
    for i in range(-exponente):
        resultado *= base
    resultado = 1 / resultado
else:
    for i in range(exponente):
        resultado *= base

# Resultado final
print(f"\n{base} elevado a la {exponente} es: {resultado}")
