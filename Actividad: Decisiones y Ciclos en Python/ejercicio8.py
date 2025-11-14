"""
Encuesta de preferencias
Solicita edad y respuesta a la pregunta: “¿Te gusta programar?” (sí/no).
 El programa debe repetirse mientras la edad ingresada sea mayor a cero. Al finalizar, muestra cuántas respuestas fueron afirmativas y cuántas}
 negativas. Controla respuestas vacías o incorrectas dentro del ciclo.


"""

cuentaNegativo = 0
cuentaPositivo = 0
flag = True

while flag:
    edad = int(input("Ingrese su edad\n"))

    if edad <= 0:
        flag = False
        continue

    liked = input("¿Te gusta programar? (si/no)\n").lower()

    if liked == "":
        print("Respuesta vacía, intente de nuevo")
        continue

    if liked == "si":
        cuentaPositivo += 1
    elif liked == "no":
        cuentaNegativo += 1
    else:
        print("Respuesta inválida, use 'si' o 'no'")
        continue

print(f"Total de respuestas positivas: {cuentaPositivo}")
print(f"Total de respuestas negativas: {cuentaNegativo}")
