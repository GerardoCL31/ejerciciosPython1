##Hacer un programa que lea o escriba un fichero según el valor de una variable “decision”:
##Si decision = 0, escribe en un fichero la ruta actual (os.getcwd()).
##Si decision = 1, lee el fichero y muestra por consola “La ruta actual es 


#Crear una clase Mascota que tenga los siguientes elementos:
#Atributos: nombre, año de nacimiento y dueño (None por defecto)
#Métodos: calcular_edad() y adoptar(nombre_dueño)

class Mascota :
    def __init__(self, nombre, anyo, duenyo=None):
        self.nombre = nombre
        self.anyo = anyo
        self.duenyo = duenyo

def calcular_edad(self):
    print(str(2025 -  self.anyo))

def adoptar(self, nombre_duenyo):
    self.duenyo = nombre_duenyo
    print(self.duenyo)

def __str__(self):
    return "MI mascotita " + self.nombre

a = Mascota("Pedrito", 2010)


#crear una función que compare tres números recibidos como parámetros, 
# e imprima por consola cuál es el número más alto.

a = 0
b = 2
c = 9


def Mayor():
    if(a > b and a > b):
        print(a)
    elif(b > a and b > c ):
        print(b)
    elif(c > b and c > a):
        print(c)

Mayor()

#Crear una función que imprima la tabla de multiplicar de un número recibido como parámetro, 
#e imprima cada multiplicación con el formato “<A> x <B> = <C>”.

def tabla_multiplicar(n):

    for i in range(1,11):
        print(f"{n} = {n*i}")

tabla_multiplicar(2)