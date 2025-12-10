# Programa para calcular el total a pagar con descuento

# Entrada del usuario
valor_compra = float(input("Ingresa el valor de la compra: "))

# Cálculo del descuento
if valor_compra > 100000:
    descuento = valor_compra * 0.10   # Aplicamos el calculo para descuento del 10%
    total = valor_compra - descuento
else:
    descuento = 0
    total = valor_compra

# Resultados
print(f"\nDescuento aplicado: ${descuento:.2f}")
print(f"Total a pagar: ${total:.2f}")
