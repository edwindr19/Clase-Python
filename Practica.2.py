import math

while True:
    entrada = input("Ingresá un número entero distinto de 0:")

    # Verificar si es número entero
    if not entrada.lstrip("-").isdigit():
        print("No ingresaste un número entero. Fin del programa.")
        break

    numero = int(entrada)

    # Si es 0 → termina
    if numero == 0:
        print("Ingresaste 0. Fin del programa.")
        break
    
    texto = input(("Ingresa una palabra o frase: "))
    cantidad_caracteres = len(texto)
    print(f"La cantidad de caracteres es: {cantidad_caracteres}")


    factorial = math.factorial(cantidad_caracteres)
    print(f"El factorial de {cantidad_caracteres} es: {factorial}")
    break