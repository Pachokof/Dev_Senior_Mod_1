# Programa para calcular el IMC y clasificar el resultado

# Entrada de datos
peso = float(input("Ingresa tu actual peso en kilogramos: "))
altura = float(input("Ingresa tu actual altura en metros: "))

# Cálculo del IMC
imc = peso / (altura ** 2)

print(f"\nTu IMC es: {imc:.2f}")

# Clasificación según el IMC
if imc < 18.5:
    print("Clasificación: Bajo peso")
elif imc < 25:
    print("Clasificación: Normal")
elif imc < 30:
    print("Clasificación: Sobrepeso")
else:
    print("Clasificación: Obesidad")

