"""
Participante elegible

Solicita la edad, si tiene licencia de conducción y si posee vehículo propio. Determina si la persona puede participar en una 

competencia, aplicando las siguientes condiciones:

    Edad mínima de 18 años.
    Licencia vigente.
    Vehículo propio o préstamo autorizado.

Evalúa con combinaciones de and y or para determinar si es Apto o No apto.

"""


edad = int(input("Ingrese su edad: \n"))
licencia = input("¿Tiene licencia de conducion? S/N \n").upper()
vehiculo = input("¿TIene vehiculo propio? S/N \n").upper()

if edad >= 18 and licencia == "S" and vehiculo == "S":
    print("Es apto ")
elif edad < 18 and licencia == "S" or licencia == "N" and vehiculo == "S" or vehiculo == "N":
    print("No apto")

else: 
    print("Ups!, Algo salio mal, vuelve a intentar")