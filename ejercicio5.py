# Programa para determinar el tipo de documento o si puede votar

# Entrada del usuario
edad = int(input("Ingresa tu actual edad: "))

# Clasificación según la edad
if edad >= 18:
    print("Si puedes votar.")
elif edad >= 7:
    print("Debe presentar tarjeta de identidad.")
else:
    print("Es menor para tener documento.")
