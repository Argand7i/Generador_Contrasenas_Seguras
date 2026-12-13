"""
Generador seguro de contraseñas
Realizado por: Javier Sebastian Balseca Zurita
Etapa 2. Desarrollo del programa seleccionado
"""
import secrets
import string
# ======================================
#               FUNCIONES
# ======================================

#Funciones principales del programa:
#validar_configuración: Se encarga de validar que la longitud de la contraseña esté entre 12 y 64 caracteres. 
#solicitar_si_no: Validar qué tipo de caracteres desea el usuario incluir en la contraseña.
#solicitar_longitud: Valida la longitud de la contraseña, antes de continuar con las preguntas.
#generar_contrasena: Genera la contraseña segura según los parámetros ingresados por el usuario.



def generar_contrasena(longitud, mayusculas, minusculas, numeros, simbolos):

    # Lista que almacenará los grupos de caracteres seleccionados.
    grupos = []

    # Agregar las letras mayúsculas si el usuario las seleccionó.
    if mayusculas: #if mayusculas == True, entonces agregamos las letras mayúsculas a la lista de grupos.
        grupos.append(string.ascii_uppercase) #append añade el grupo de caracteres a la lista

    # Agregar las letras minúsculas si el usuario las seleccionó.
    if minusculas: #if minusculas == True, entonces agregamos las letras minúsculas a la lista de grupos.
        grupos.append(string.ascii_lowercase)

    # Agregar los números si el usuario los seleccionó.
    if numeros: #if numeros == True, entonces agregamos los números a la lista de grupos.
        grupos.append(string.digits)

    # Agregar los símbolos si el usuario los seleccionó.
    if simbolos:#if simbolos == True, entonces agregamos los símbolos a la lista de grupos.
        grupos.append("!@#$%&*?-_")

    # Comprobar que exista al menos un grupo seleccionado.
    if not grupos:
        raise ValueError("Debes seleccionar al menos un tipo de carácter.")

    
    # Lista vacia donde construiremos la contraseña
    caracteres = []

    # Garantizar un carácter de cada grupo seleccionado.
    for grupo in grupos: # Grupos es nuestro iterador dentro de la listo grupos que creamos arriba
        caracteres.append(secrets.choice(grupo))# Secrerts selecciona un caracter aleatorio de cada grupo de caracteres que el usuario seleccionó para su contraseña
    #Aquí garantizamos que la contraseña tenga al menos un caracter de cada grupo seleccionado por el usuario. 

    # Combinar todos los grupos para completar la contraseña.
    permitidos = "".join(grupos) 

    # While Agrega caracteres aleatorios de la lista "permitidos" hasta alcanzar la longitud solicitada.
    while len(caracteres) < longitud: #garantizamos que la contraseña tenga la longitud deseada por el usuario.
        caracteres.append(secrets.choice(permitidos))

    # Mezclar los caracteres mediante aleatoriedad segura.
    for i in range(len(caracteres) - 1, 0, -1): #Algoritmo Fisher–Yates
        j = secrets.randbelow(i + 1)
        caracteres[i], caracteres[j] = caracteres[j], caracteres[i]

    # Convertir la lista de caracteres en una cadena de texto.
    contrasena = "".join(caracteres)#con "" unimos sin espacios los grupos que seleccionò el usuario para formar la contraseña final.

    # Devolver la contraseña al controlador.
    return contrasena

#Definimos nuestra funcion y declaramos 5 variables de entrada, longitud, mayusculas, minusculas, numeros y simbolos.
def validar_configuracion(longitud, mayusculas, minusculas, numeros, simbolos):
    # Ciclo IF para validar la longitud (Entre 12 y 64 caracteres)
    if longitud < 12 or longitud > 64:
        return False, "La longitud debe estar entre 12 y 64 caracteres."  #En caso de que no cumpla la longitud, mostramos un mensaje de error. 

    # Ciclo IF para validar que al menos un tipo de variable sea seleccionado por el usuario
    if not (mayusculas or minusculas or numeros or simbolos):
        return False, "Debes seleccionar al menos un tipo de caracter."

    # Si ambas condiciones se cumplen, la configuración es admisible.
    return True, "Configuración válida."


def solicitar_longitud():

    # Repetir la pregunta hasta recibir una longitud válida.
    while True:

        # Solicitar al usuario la longitud de la contraseña.
        longitud = input("Ingresa la longitud deseada para tu contraseña (12-64): ")

        # Verificar si el usuario escribió un número entero positivo.
        if not longitud.isdigit():
            print("Debes ingresar un número válido.")
            continue #Si no es un input valido regresamos al inicio del bucle para volver a preguntar.

        # Convertir el texto ingresado a un número entero.
        longitud = int(longitud)

        # Verificar que la longitud esté entre 12 y 64.
        if 12 <= longitud <= 64:
            return longitud #Devuelve la longitud si es válida y sale del bucle.

        # Mostrar un error si la longitud está fuera del rango.
        print("La longitud debe ser entre 12 a 64 caracteres.")


#Definicmos nuestra variable "pregunta" para que el usuario pueda responder si desea incluir mayusculas, minusculas, numeros y simbolos en su contraseña.
def solicitar_si_no(pregunta):
    # Usar un bucle para volver a preguntar si la respuesta no es válida.
    while True:
        respuesta = input(pregunta + " (s/n): ").strip().lower()
        #Strip limpia los espacios en blanco al inicio y al final de la cadena, y lower convierte la cadena a minúsculas.
        if respuesta in ("s", "n"):
            return respuesta == "s" # Devuelve True si la respuesta es 's', False si es 'n'.
        print("Escribe 's' para Sí o 'n' para No.")

# ======================================
#           FUNCIÓN PRINCIPAL
# ======================================
def main():
    # Mostrar el título una sola vez al iniciar el programa.
    print("Generador de contraseñas seguras")

    # Bucle principal: permite generar varias contraseñas sin reiniciar.
    while True:

        # Pedir una longitud válida para esta contraseña.
        longitud = solicitar_longitud()

        # Repetir la selección de categorías hasta que sea válida.
        while True:
            mayusculas = solicitar_si_no("¿Incluir mayúsculas?")
            minusculas = solicitar_si_no("¿Incluir minúsculas?")
            numeros = solicitar_si_no("¿Incluir números?")
            simbolos = solicitar_si_no("¿Incluir símbolos?")

            # El validador devuelve un booleano y un mensaje explicativo.
            valido, mensaje = validar_configuracion(
                longitud, mayusculas, minusculas, numeros, simbolos
            )
            print(mensaje)

            if valido:
                break  # Salir del bucle de configuración; ya es válida.

            # Si todos los grupos fueron rechazados, repetir las preguntas.
            print("Vuelve a seleccionar los tipos de caracteres.")

        # Generar la contraseña con la configuración comprobada.
        contrasena = generar_contrasena(
            longitud, mayusculas, minusculas, numeros, simbolos
        )
        print("Contraseña generada:", contrasena)

        # Preguntar si se desea comenzar una nueva generación.
        if not solicitar_si_no("¿Deseas generar otra contraseña?"):
            print("¡Gracias por utilizar el generador!")
            break  # Salir del bucle principal y finalizar el programa.


# Ejecutar el programa solo cuando este archivo se inicia directamente.
if __name__ == "__main__":
    main()
