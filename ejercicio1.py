# Programa para descomponer una cantidad en billetes de diferentes denominaciones

# Entrada del usuario
cantidad = int(input("Ingresa una cantidad de dinero: "))

# Denominaciones disponibles
denominaciones = [50000, 20000, 10000, 5000, 2000, 1000]

print("\nDescomposición en billetes:")

# Proceso de descomposición
for billete in denominaciones:
    cantidad_billetes = cantidad // billete    # División entera: cuántos billetes caben
    cantidad = cantidad % billete              # Módulo: el resto pendiente
    print(f"Billetes de {billete}: {cantidad_billetes}")
