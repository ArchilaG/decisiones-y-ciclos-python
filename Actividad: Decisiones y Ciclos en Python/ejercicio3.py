"""
Control de acceso

Pide un nombre de usuario y un código numérico. Permite el
 ingreso solo si el usuario no está en la lista restringida y su código cumple al menos una de las siguientes condiciones:

    Es múltiplo de 2.
    Termina en 7.

Debe mostrar un mensaje distinto según el motivo del rechazo. Elabora un 
diagrama de flujo que represente la decisión principal.



"""

parar = True

while parar:
    restringuida = ["carlos", "diego", "felipe"]

    nombre = input("ingrese su nombre (en minuscula)\n").lower()
    numero = int(input("Ingrese un numero\n"))
    final = str(numero)[-1]

    multiplo = (numero % 2 == 0)
    termina_en_7 = (final == "7")

    if nombre in restringuida:
        print("No se pudo registrar porque su nombre ha sido baneado")
    elif multiplo or termina_en_7:
        print("Registrado con exito!")
        parar = False
    else:
        print("Acceso denegado: el número no cumple las condiciones")

    
    