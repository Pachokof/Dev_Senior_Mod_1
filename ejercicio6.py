# Programa que simula un intento de acceso con contraseña

clave_correcta = "12345678"   # Puedes cambiarla si deseas
intentos = 3               # Máximo de intentos permitidos

for i in range(intentos):
    clave_ingresada = input("Ingresa la contraseña: ")

    if clave_ingresada == clave_correcta:
        print("\nAcceso concedido. ¡Bienvenido!")
        break
    else:
        print("Contraseña incorrecta.\n")

# Si el ciclo termina sin haber acertado:
else:
    print("Acceso bloqueado")
