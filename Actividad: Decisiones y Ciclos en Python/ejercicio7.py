"""
Clasificación de cliente

Pide el valor total de una compra y el tipo de membresía. Clasifica al cliente como:

    Premium → monto alto y membresía activa.
    Frecuente → monto medio o membresía temporal.
    Regular → cualquier otro caso.

Si el monto es inválido, muestra un mensaje de error.


"""


compra = float(input("Ingrese el valor de la compra \n"))
membresia = input("Que tipo de menbresia tiene \
                  PREMIUM\
                  FRECUENTE\
                  REGULAR \n").upper()

if compra >= 100000 or membresia == "PREMIUM":
    print("Su membresia sigue activa")
elif compra >= 50000 and compra < 100000 or membresia == "FRECUENTE":
    print("Membresia Temporal")
elif compra < 50000 and compra > 0 or membresia == "REGULAR":
    print("REGULAR")
else:
    print("Monto invalido")