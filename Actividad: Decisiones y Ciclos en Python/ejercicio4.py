"""
Registro de asistentes

Crea un ciclo que solicite nombres hasta que se escriba “FIN”. Al finalizar, muestra:

    El total de nombres ingresados.
    Si hay nombres repetidos.

El programa debe ignorar entradas vacías y evitar estructuras automáticas de comparación.


"""

nombres = []
repetido = False

while True:
    nombre = input("Ingrese nombre en minusculas\n")

    if nombre == "FIN":
        break
    if nombre == "":
        continue

    existe = False
    for n in nombres:
        if n == nombre:
            existe = True
            break

    if existe:
        print("El nombre ya fue ingresado")
        repetido = True
    else:
        nombres.append(nombre)

print(f"Total de nombres ingresados {len(nombres)}")
if repetido:
    print("Hay nombres repetidos")
else:
    print("No hay nombres repetidos")
  