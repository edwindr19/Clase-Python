
import math

while True:
    
    entrada = input("Ingresa un número entero (0 para salir): ")

    
    if not entrada.isdigit() and not (entrada.startswith('-') and entrada[1:].isdigit()):
        print("No ingresaste un número entero. El programa finaliza.")
        break

    numero = int(entrada)

    if numero == 0:
        print("Has ingresado 0. El programa finaliza.")
        break

    texto = input("Ingresa una palabra o frase: ")
    cantidad_caracteres = len(texto)
    print(f"La cantidad de caracteres es: {cantidad_caracteres}")


    factorial = math.factorial(cantidad_caracteres)
    print(f"El factorial de {cantidad_caracteres} es: {factorial}")

    if factorial % 2 == 0:
        print("El resultado del factorial es PAR.")
    else:
        print("El resultado del factorial es IMPAR.")

    print("\n--- Repetimos el proceso ---\n")