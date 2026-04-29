print("Bienvenidos a python")
nombre = "Unai"
Edad = 31
print(f"Mi nombre es {nombre} y tengo {Edad} años")
numero1 = 520
numero2 = 3
resultado = numero1 * numero2
print(f"El resultado de multiplicar {numero1} por {numero2} es {resultado}")
if resultado < 100:
    print("El resultado es menor que 100")
elif 100 < resultado < 200:
    print("El resultado es mayor 100 pero menor que 200")
else:
    print("El resultado es mayor que 200")
if  (100 < resultado < 200) and type(resultado) == int:
    print("El resultado es un número entero mayor que 100 pero menor que 200 y es de tipo entero")
else:    print("El resultado no es un número entero mayor que 100 pero menor que 200 o no es de tipo entero")
texto1 = "Esta frase empieza por aqui"
texto2 = " y termina por aqui"
texto_completo = texto1 + texto2
if type(texto_completo) == str or type(texto_completo) == int:
    print("El resultado es un texto")
else:
    print("El resultado no es un texto")
#El usuario tiene que adivinar un numero entre el 1 y el 10
numeroSecreto = 7
tries = 0
numeroUsuario = int(input("Adivina el número secreto entre 1 y 10: "))
while numeroUsuario != numeroSecreto and tries < 2:
    print("Número incorrecto, intenta de nuevo")
    numeroUsuario = int(input("Adivina el número secreto entre 1 y 10: "))
    tries += 1
if numeroUsuario == numeroSecreto:
    print("¡Felicidades! Has adivinado el número secreto")
else:
    print("Lo siento, no has adivinado el número secreto")
#Contar los números pares del 1 al 10
contadorPares = 0
for i in range(1, 11):
    if i % 2 == 0:
        contadorPares += 1
print(f"El número de pares del 1 al 10 es: {contadorPares}")
#Calcular si un año fue visiesto o no
visiesto = False
while visiesto is False:
    try:
        año = int(input("Introduce un año para saber si es bisiesto o no: "))
        if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
            print(f"El año {año} es bisiesto")
            visiesto = True
        else:
            print(f"El año {año} no es bisiesto")
    except ValueError:
        print("Por favor, introduce un número válido para el año")
#Crear una función que calcule la medía de una lista de números
from random import randint
import statistics
def calcular_media(lista_numeros):
    total = 0
    if len(lista_numeros) == 0:
        return 0
    else:
        media = statistics.mean(lista_numeros)
        return media
#Crear función que calcule el factorial de un número
def calcular_factorial(media):
    import math
    Factorial = 0
    if media <0 or type(media) != int:
        return "El número debe ser un entero positivo"
    else:
        Factorial = math.sqrt(media)
        return Factorial
#Crear un numero aleatorio entre el 1 y el 10
def generar_numero_aleatorio():
    from random import randint
    numeroAleatorio = randint(1, 10)
    print(f"El número aleatorio generado es: {numeroAleatorio}")
    return numeroAleatorio
#Function call
lista_numeros = [5, 17, 15, 11, 9]
media = calcular_media(lista_numeros)
print(f"La media de la lista es: {media}")
factorial = calcular_factorial(media)
print(f"El factorial de la media es: {factorial}")
numero_aleatorio = generar_numero_aleatorio()