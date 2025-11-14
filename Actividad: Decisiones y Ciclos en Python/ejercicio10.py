"""
Panel de control doméstico

Desarrolla un sistema por consola que simule el control de una vivienda:

    Menú con opciones para encender luces, activar calefacción, ver estado o salir.
    Las luces solo pueden encenderse si es de noche.
    La calefacción solo puede activarse si la temperatura es menor a 18 °C y las luces están encendidas.
    El sistema debe conservar el estado entre acciones y validar combinaciones imposibles.

Incluye un diagrama de flujo que muestre la lógica de las condiciones principales.


"""



lucesEncendidas = False
calefaccionEncendida = False
flag = True

while flag:
    print("\n======== MENÚ ========")
    print("1. Encender Luces")
    print("2. Activar Calefacción")
    print("3. Ver Estado")
    print("4. Salir")
    opcion = input("Ingrese una opción: \n")

    match opcion:
        case "1":
            momento = input("¿Es de día o de noche?\n").lower()
            if momento == "noche":
                lucesEncendidas = True
                print("Luces encendidas.")
            elif momento == "dia":
                print("No se pueden encender las luces durante el día.")
            else:
                print("Opción no válida.")

        case "2":
            if not lucesEncendidas:
                print("No puedes activar la calefacción si las luces están apagadas.")
            else:
                temp = int(input("¿Cuál es la temperatura actual?\n"))
                if temp < 18:
                    calefaccionEncendida = True
                    print("Calefacción encendida.")
                else:
                    print("La temperatura es alta, no se activa la calefacción.")

        case "3":
            print(f"Luces: {'Encendidas' if lucesEncendidas else 'Apagadas'}")
            print(f"Calefacción: {'Encendida' if calefaccionEncendida else 'Apagada'}")

        case "4":
            flag = False
            print("Saliendo del sistema...")

        case _:
            print("Opción no válida, intente de nuevo.")





            