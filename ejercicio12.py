# Programa para calcular el salario final de un trabajador

# Entradas del usuario
horas_trabajadas = float(input("Ingresa las horas trabajadas: "))
valor_hora = float(input("Ingresa el valor por hora: "))

# Cálculo del salario
if horas_trabajadas > 40:
    horas_normales = 40
    horas_extras = horas_trabajadas - 40

    salario_normal = horas_normales * valor_hora
    salario_extras = horas_extras * (valor_hora * 1.5)

    salario_final = salario_normal + salario_extras
else:
    salario_final = horas_trabajadas * valor_hora

# Resultado
print(f"\nEl salario final del trabajador es: ${salario_final:.2f}")
