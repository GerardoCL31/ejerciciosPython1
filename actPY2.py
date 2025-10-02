#Hola, usuario
#Pide al usuario su nombre y salúdalo con un mensaje personalizado.

#nombre=input("Cual es tu nombre: ")
#print ("buenas tardes ", nombre )
#-------------------------------------------------------------------------
#edad=int(input("Introduce tu edad: "))
#print("Tu edad es: ", edad)

#num1 = int(input("Ingrese numero 1:"))
#num2 = int(input("Ingrese numero 2:"))

#suma = num1 + num2

#print("La suma es:",suma)
#-------------------------------------------------------------------------
#cm=int(input("Introduce los dentimetro para convertirlos a metros"))

#metros=cm/100

#print("Estos cm son:", cm, "son estos metros:", metros)

#-------------------------------------------------------------------------

#num1=int(input("inserte numero para saber si es par:"))

#if num1%2 == 0:
#    print("es par")
#else:
#    print("Es impar")

#-------------------------------------------------------------------------
#num1= int(input("Ingrese numero 1:"))
#num2= int(input("Ingrese numero 2:"))

#if num1>num2:
#    print(f"{num1}, es mayor que "f"{num2}")
#else:
#    print(f"{num2} es mayor que "f"{num1}")
#-------------------------------------------------------------------------

#num1=int(input("Intrduce numero 1:"))
#num2= int(input("Introduce numero2:"))

#-------------------------------------------------------------------------
##if num1>num2:
#    print(num1, "es mayor")
#elif num2> num1:
#    print(num2, "Es mayor")
#else:
#    print(num1, num2, "Son iguales")

#-------------------------------------------------------------------------

#edad=int(input("Introduce edad: "))

#if edad < 12:
#    print("Eres niño")
#elif edad< 18:
#    print("Eres adolescente")
#elif edad>=18:
#    print("Eres adulto")

#-------------------------------------------------------------------------

##num=int(input("Inserte numero"))
##contador=0

##while contador <=10:
#    print(f"{num} * "f"{contador}")
#    contador +=1

#contador=0

#while contador<=100:
#    print(contador)
#    contador += 1

#num= int(input("Ingresa numero: "))

#suma = 0
#contador = 0

#while contador <= num:
#    suma = suma + contador
#    contador+=1
#print(suma)

#Fruta=["pera","manzana", "piña", "platano", "melon"]

#FrutaUser=input("Cual es tu fruta:")

#if FrutaUser.lower() in Fruta:
#    print("La fruta es correcta")
#else:
#    print("No es correcta")


def factorial(num):
    contador=1
    facto=1
    while contador<= num:
        facto= facto * contador
        contador += 1
    return facto

print(factorial(4))

    