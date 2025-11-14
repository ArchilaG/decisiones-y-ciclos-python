"""
Intentos limitados
Simula un inicio de sesión con usuario y contraseña predefinidos. Permite hasta tres intentos.
 Si ambos campos están vacíos, el intento no cuenta. Finaliza al alcanzar el máximo o lograr acceso exitoso. 
Evalúa cada combinación con operadores lógicos y muestra el motivo del fallo.

"""
intentos = 1

while intentos <= 3:
    user = input("Ingresa el usuario \n") #pepito123
    pasword = input("Ingresa la contraseña \n") #juanito234

    if user == "pepito123" and pasword == "juanito234":

        print("Acceso Exitoso")
        break
    elif user != "pepito123" and pasword == "juanito234":
        print("Usuario incorrecto")
        print("Intente de nuevo")
        continue
    elif user == "pepito123" and pasword != "juanito234":
        print("Contraseña incorrecta")
        print("Intente de nuevo")
   
    elif user != "pepito123" and pasword != "juanito234":
        print("Todo esta incorrecto")
    
    
    
    intentos = intentos+1
    
    

