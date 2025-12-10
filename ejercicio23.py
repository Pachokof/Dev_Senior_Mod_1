# Programa que calcula la suma de los dígitos de un número entero positivo sin convertirlo a texto

n = int(input("Ingresa un número entero positivo: "))

if n > 0:
    suma = 0
    while n > 0:
        digito = n % 10      # Último dígito
        suma += digito       # Acumular
        n //= 10             # Eliminar el último dígito
    print(f"La suma de los dígitos es: {suma}")
else:
    print("Debes ingresar un número entero positivo.")
