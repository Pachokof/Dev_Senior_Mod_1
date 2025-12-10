# Programa: Calculadora con menú interactivo

while True:
    print("\n=== CALCULADORA ===")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    # Opción Salir
    if opcion == "5":
        print("Saliendo de la calculadora... ¡Hasta luego!")
        break

    # Solicitar números solo si la opción es válida
    if opcion in ("1", "2", "3", "4"):
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
    else:
        print("Opción no válida. Intenta de nuevo.")
        continue

    # Operaciones
    if opcion == "1":
        print(f"Resultado: {num1 + num2}")
    elif opcion == "2":
        print(f"Resultado: {num1 - num2}")
    elif opcion == "3":
        print(f"Resultado: {num1 * num2}")
    elif opcion == "4":
        if num2 != 0:
            print(f"Resultado: {num1 / num2}")
        else:
            print("Error: No se puede dividir entre cero.")

