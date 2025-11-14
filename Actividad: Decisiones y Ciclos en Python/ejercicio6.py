"""
Análisis numérico

Solicita tres números enteros y determina:

    Si los tres son positivos.
    Si al menos uno es negativo.
    Si exactamente uno es cero.

Debe analizar todas las combinaciones mediante condiciones encadenadas.



"""

number1 = int(input("Ingrese un numero para comparar \n"))
number2 = int(input("Ingrese un numero para comparar \n"))
number3 = int(input("Ingrese un numero para comparar \n"))

if number1 > 0 and number2 > 0 and number3 > 0:
    print("Los tres numeros son positivos")
elif number1 <= 0 or number2 <= 0 or number3 <= 0:
    print("Hay un  numero negativo o varios negativos")
elif number1 == 0 or number2 == 0 or number3 == 0:
    print("Hay un numero que es cero o algunos ceros")
else:
    print("Hay variedad de numeros")

print("Para saber cual es el numero negativo, positivo o cero, espera la siguiente actualizacion :D!")
print("PSDT: El desarrollador apenas esta aprendiendo ")
    