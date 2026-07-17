try:
    edad = int(input("Ingrese su edad: "))
    print("Su edad es:", edad)

except ValueError:
    print("Error: Debe ingresar un número entero válido.")

print("Programa finalizado.")