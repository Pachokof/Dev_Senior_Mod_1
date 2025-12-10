# Programa que determina si un número es un número Armstrong

n = int(input("Ingresa un número entero positivo: "))

if n >= 0:
    numero_original = n
    suma = 0

    # Contar cuántos dígitos tiene el número
    digitos = 0
    temp = n
    while temp > 0:
        temp //= 10
        digitos += 1

    # Calcular la suma de cada dígito elevado a la cantidad de dígitos
    temp = n
    while temp > 0:
        digito = temp % 10
        suma += digito ** digitos
        temp //= 10

    # Comparar la suma con el número original
    if suma == numero_original:
        print(f"{numero_original} es un número ARMSTRONG.")
    else:
        print(f"{numero_original} NO es un número Armstrong.")
else:
    print("Debes ingresar un número entero positivo.")
