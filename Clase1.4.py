def saludar():
    print("Hola jonatan")
saludar()

def calcular_edad(anio_nacimiento, anio_actual):
    print ("La edad actual es: ", anio_actual-anio_nacimiento)

#a = int (input("Ingrese su año de nacimiento: "))
#b = int (input("Ingrese el año actual: "))
#calcular_edad(a,b)

#Funciones con return
def calcular_iva(precio,iva):
    return precio*iva 

resultado= calcular_iva(10,0.15)
print(f"El iva es: {resultado}")

#funciones con valores por defecto
def calcular_iva(precio,iva=0.15):
    return precio*iva
resultado = calcular_iva(100)
print(F"El iva es: {resultado}")

#funciones con lista
def calcular_par(numeros):
    for i in numeros:
        if i%2==0:
            print(f"Es par {i}")
        else:
            print(f"Es impar {i}")
lista_numeros=range(0,10)
calcular_par(lista_numeros)

#funcion con tupla
def suma_numeros(*a):
    return sum(a)
print(suma_numeros(1,2,3))

#fincion con diccionario
def estudiantes(**lista_de_estudiantes):
    total = sum(lista_de_estudiantes.values())
    print(total)
    for nombre, edad in lista_de_estudiantes.items():
        print("El estudiante", nombre, "tiene",edad,"anios")
estudiantes(juan=10,pedro=2,carlos=30,Ronaldo=13,jonathan=12)