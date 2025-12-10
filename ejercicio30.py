# Ejercicio 30 - Parqueadero

# Solicitar horas
horas = int(input("Ingrese las horas de permanencia: "))

# Solicitar tipo de vehículo
tipo = input("Ingrese el tipo de vehículo (carro/moto): ").lower()

# Validar tipo y asignar tarifa
if tipo == "carro":
    tarifa = 5000
elif tipo == "moto":
    tarifa = 2000
else:
    print("Tipo de vehículo no válido.")
    exit()

# Calcular total inicial
total = horas * tarifa

# Aplicar descuento del 10% si supera 10 horas
if horas > 10:
    total = total * 0.9

# Mostrar resultado
print(f"El total a pagar es: ${total:,.0f}")

