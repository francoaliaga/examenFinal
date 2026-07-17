try:
    dividendo = float(input("Ingrese el dividendo: "))
    divisor = float(input("Ingrese el divisor: "))

    resultado = dividendo / divisor

    print("El resultado de la división es:", resultado)

except ZeroDivisionError:
    print("Error: No se puede dividir entre cero.")

print("Programa finalizado.")