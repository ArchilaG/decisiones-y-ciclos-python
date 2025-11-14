"""
Crea un archivo llamado investigacion_bucles.md donde respondas:

    Diferencias entre un bucle controlado por contador y un bucle controlado por condición.
    Ejemplos cotidianos que representen el uso de cada tipo de bucle.
    Cuándo es más apropiado usar while en lugar de for.
    Qué es un bucle infinito, cómo prevenirlo y cómo detectarlo durante la ejecución.
    Qué función cumplen las sentencias break y continue dentro de un ciclo.
    Explica el error lógico más común al usar while y cómo evitarlo.

El archivo debe incluir títulos, subtítulos y ejemplos descriptivos en formato Markdown.
"""

## Diferencia entre un bucle controlado por contador:

UN bucle controlado por contador es aquel que sabes cuantas veces se va a repetir,
ejemplo:
```py
for i in range(5): #EL numero de repeticiones esta definido y controla el contador
    print("Hola")
 
```
En este caso no depende de una condicion logica, sino de un numero para que se pueda repetir.


## Diferencia entre un bucle controlador por condicion:
No sabes cuantas veces se va a repetir, se repite mientras la condicion sea verdadera
en este caso se usa normalmente en el while, ejemplo:
```py

texto = ""
while texto != "salir": #Mientras no coloque salir, entonces se repetira infinitamente
    texto = input("Escribe algo: ")

```
Depende de que la condicion para que se pueda ejecutar (Verdadero o Falso)
Puede repetirse pocas o muchas veces


## Ejemplos cotidianos:
 Bueno, hablare desde mi experiencia claro esta. Para mi un bucle por contador en mi vida cotidiana, seria cuando tomo o agarro un plato de comida y con la cuchara cojo la comida y pues como, cuando ya se acabe la comida del plato o este lleno ya abria acabado ese bucle en el que estaba, es decir que mientras mas cuchadas de mas se va acercando al fin.
 
 Para el bucle controlado por decision, pongamos un ejemplo simple de trabajo.
 Estoy trabajando o excanvado en un lugar con la pala , haciendo un hueco pues. y no paro hasta que la persona que necesite eso entonces me diga que ya pare. Obviamente hay muchos mas ejemplos en los dos casos de bucles pero para entenderlo un poco mas entonces aplico  a este. Como cuando uno esta con la pareja y se abraza , hasta que una de las dos deje de abrazar o diga que no.

 ## Cuándo es más apropiado usar while en lugar de for:

 Yo diria que asi lo mas simple posible que el while es un inicio de usuario por ejemplo, siempre se ejecutara siempre y cuando el usuario no coloque bien su contraseña o su usuario, ya cuando lo use pues se rompa el ciclo, es como que el while persiste como una mujer celosa hasta que sepa la verdad pues o la mentira.
 En cambio el for lo usaria yo para recorrer algo, una lista, diccionario, etc. o hacer un contador para pues contar finitamente.

 ## ¿Que es un bucle infinito,cómo prevenirlo y cómo detectarlo durante la ejecución?

Un bucle infinito para mi seria algo que no se puede parar , teoricamente hablando, perooooo tambien se puede prevenir o detectarlo. Para prevenirlo es necesario se puede verificar la vaiable que se esta ejecutando a la hora de decirle a la condicion que se rompa, hay que tomar en cuenta que es necesario saber tambien la identacion, si no se usa bien la identacion entonces se seguira ejecutando, o tambien se puede hacer lo que seria el break que es como cortar de una vez el ciclo a la fuerza, asi lo veria yo. Para detectarlo seria demasiadamente facil ya que todo se ve o se ejecuta en la terminal de dicho lenguaje(en este caso python), se puede ver si el programa esta muy lento, si nunca sale de la terminal o de los mensajes que dice y asi, mi punto de vista es asi.

## ¿Qué función cumplen las sentencias break y continue dentro de un ciclo?
Bueno ya acabe de aclarar que hace el **break**, que en español basicamente es romper el ciclo , cortarlo asi de one, no le deja ni respirar cuando ya lo corto.
El **continue** en español se traduce al continuar, es decir que o puede seguir el ciclo o puede seguir a la siguiente linea de codigo o condicion en este caso sigue al siguiente ciclo.

## Explica el error lógico más común al usar while y cómo evitarlo.

El error mas comun es no cambiar la variable que controla la condicion, esto causa que el ciclo nunca termine, ejemplo:

```py
x = 0
while x < 5:
    print(x)
    
```
