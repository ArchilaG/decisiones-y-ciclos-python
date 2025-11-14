"""
Etapa vital y formativa

Solicita la edad y el nivel educativo de una persona. Clasifica su etapa según las siguientes reglas:

    Menor de 6 años → Infante
    Entre 6 y 17 años y estudia → Estudiante escolar
    Entre 18 y 25 años y estudia → Universitario
    Mayor de 25 años y trabaja → Adulto activo
    Mayor de 60 años y no trabaja → Adulto mayor jubilado
    En cualquier otro caso → No determinado

Valida que la edad sea coherente y utiliza condiciones encadenadas con operadores lógicos.

"""

edad = int(input("Ingrese su edad: \n"))

nivelEducativo = input("¿Nivel educativo actual? ¿Estudia, trabaja, nada o  Jubilado? \n").lower()

if edad < 6 and edad > 0:
    print(f"Infante {edad} años")
elif edad >= 6 and edad <= 17 and nivelEducativo == "estudia":
    print("Estudiante Escolar")
elif edad >= 18 and edad <= 25 and nivelEducativo == "estudia":
    print("Universitario")
elif edad > 25 and edad <= 60 and nivelEducativo == "trabaja":
    print("Adulto activo")
elif edad > 60 and nivelEducativo == "jubilado":
    print("Adulto mayor jubilado")
else:
    print("No determinado")
