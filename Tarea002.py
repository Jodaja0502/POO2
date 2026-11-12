def bienvenida():
    nombre = input("Ingrese el nombre ")
    print("Bienvenido", nombre, "\n")

def preguntas():
    print("\n1. Acceso a caracteres de una cadena")
    print("2. Corte (slicing) de cadenas")
    print("3. Tipo de dato de un número decimal")
    print("4. Multiplicación de cadenas")
    print("5. Intersección de conjuntos")
    print("6. Uso de range()")
    print("7. Uso de break en un ciclo")
    print("8. Estructuras condicionales")
    print("9. Recorrido de diccionarios")
    print("10. Ciclos anidados")
    print("11. Pregunta extra")
    print("12. Regresar")

def pregunta_1():
    print("ciudad = Paute y\nprint(ciudad[-1].upper())")
    ciudad = "Paute y"
    print(ciudad[-1].upper())

def pregunta_2():
    print("texto = TEC Azuay\nprint(texto[4:7])")
    texto = "TEC Azuay"
    print(texto[4:7])

def pregunta_3():
    print("print(type(10.0))")
    print(type(10.0))

def pregunta_4():
    print("print('ab' * 3)")
    print("ab" * 3)

def pregunta_5():
    print("a = {1, 2, 3, 4}\nb = {3, 4, 5}\nprint(len(a & b)) ")
    a = {1, 2, 3, 4}
    b = {3, 4, 5}
    print(len(a & b))

def pregunta_6():
    print("for i in range(1, 10, 3):\n   print(i, end=' ')")
    for i in range(1, 10, 3):
        print(i, end=" ")

def pregunta_7():
    print("for n in [1, 2, 3, 4]:\n   if n == 3:\n   break")
    for n in [1, 2, 3, 4]:
        if n == 3:
            break
    print(n, end=" ")

def pregunta_8():
    print("saldo = 350\nif saldo >= 1000:\nprint('Oro')\nelif saldo >= 100:\nprint('Plata')\nelse:\nprint('Básica')")
    saldo = 350
    if saldo >= 1000:
        print("Oro")
    elif saldo >= 100:
        print("Plata")
    else:
        print("Básica")

def pregunta_9():
    print("notas = {'Ana': 10, 'Luis': 8}\nfor nombre, nota in notas.items():\n   print(f'nombre:nota', end=' ')")
    notas = {"Ana": 10, "Luis": 8}
    for nombre, nota in notas.items():
        print(f"{nombre}:{nota}", end=" ")

def pregunta_10():
    print("for i in range(3):\n  for j in range(2):\n  print('*', end='')")
    for i in range(3):
        for j in range(2):
            print("*", end="")

def pregunta_11():

    print("Muestre cada producto con sus unidades, alineado.\nCree con una comprensión una lista de los productos con menos de 10 unidades.\nMuestre el total de unidades del inventario.\nEscriba su código Python completo en el cuadro de respuesta. Respete la sangría de 4 espacios")
    stock = {"laptop": 4, "mouse": 35, "teclado": 8, "monitor": 12, "webcam": 2}
    for producto, unidades in stock.items():
        print(f"{producto}: {unidades}")
    poco_stock = []
    for producto, unidades in stock.items():
        if unidades < 10:
            poco_stock.append(producto)
    print("Productos con menos de 10 unidades:", poco_stock)
    print("Total de unidades:", sum(stock.values()))

def preguntas_opcion():
    pregunta = "0"
    while pregunta != "12":
        preguntas()
        pregunta = input("Ingrese un numero: ")
        print(" ")
        if pregunta == "1":
            pregunta_1()
        elif pregunta == "2":
            pregunta_2()
        elif pregunta == "3":
            pregunta_3()
        elif pregunta == "4":
            pregunta_4()
        elif pregunta == "5":
            pregunta_5()
        elif pregunta == "6":
            pregunta_6()
        elif pregunta == "7":
            pregunta_7()
        elif pregunta == "8":
            pregunta_8()
        elif pregunta == "9":
            pregunta_9()
        elif pregunta == "10":
            pregunta_10()
        elif pregunta == "11":
            pregunta_11()
        elif pregunta == "12":
            print("Regresando....")

def menu():
    while True:
        print("\nMenu")
        print("1:Ingrese nombre")
        print("2:Menu de preguntas")
        print("3:Salir")
        opcion = input("Ingrese el numero ")
        if opcion == "1":
            bienvenida()
        elif opcion == "2":
            preguntas_opcion()
        elif opcion == "3":
            print("Saliendo")
            break

menu()