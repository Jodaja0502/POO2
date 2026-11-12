#Ejercicio1
#¿Qué imprime el siguiente código?
ciudad = "Paute y"
print(ciudad[-1].upper())

#Ejercicio2
#¿Qué imprime el siguiente código?
texto = "TEC Azuay"
print(texto[4:7])

#Ejercicio3
#¿Qué imprime el siguiente código?
print(type(10.0))

#Ejercicio4
#¿Qué imprime el siguiente código?

print("ab" * 3)

#Ejercicio5
#¿Qué imprime el siguiente código?

a = {1, 2, 3, 4}
b = {3, 4, 5}
print(len(a & b))

#Ejercicio6
#¿Qué imprime el siguiente código?

for i in range(1, 10, 3):
    print(i, end=" ")

#Ejercicio7
#¿Qué imprime el siguiente código?

for n in [1, 2, 3, 4]:
    if n == 3:
        break
    print(n, end=" ")

#Ejercicio8
#¿Qué imprime el siguiente código?

saldo = 350
if saldo >= 1000:
    print("Oro")
elif saldo >= 100:
    print("Plata")
else:
    print("Básica")

#Ejercicio9
#¿Qué imprime el siguiente código?

notas = {"Ana": 10, "Luis": 8}
for nombre, nota in notas.items():
    print(f"{nombre}:{nota}", end=" ")

#Ejercicio0
#¿Cuántas veces se imprime «*» en el siguiente código?

for i in range(3):
    for j in range(2):
        print("*", end="")

#Ejercicio'
"""
Ejercicio 6. Inventario con poco stock

Con el diccionario stock = {"laptop": 4, "mouse": 35, "teclado": 8, "monitor": 12, "webcam": 2}:

Muestre cada producto con sus unidades, alineado.
Cree con una comprensión una lista de los productos con menos de 10 unidades.
Muestre el total de unidades del inventario.
Escriba su código Python completo en el cuadro de respuesta. Respete la sangría de 4 espacios.
"""
#stock = {"laptop": 4, "mouse": 35, "teclado": 8, "monitor": 12, "webcam": 2}
# Escriba su solución aquí
#print(stock)
#nueva ={[stock][0][laptop],[stock][2][teclado],[stock][4][webcam]}
#print(nueva)

#menu de usuario 1: ingrese nombre. mensaje de bienvenida 2: Menu de preguntas. 12: salir 13:regresar al menu principal 3:salir
stock = {"laptop": 4, "mouse": 35, "teclado": 8, "monitor": 12, "webcam": 2}
for producto, unidades in stock.items():
    print(f"{producto}: {unidades}")
poco_stock = []
for producto, unidades in stock.items():
    if unidades < 10:
        poco_stock.append(producto)
    print("Productos con menos de 10 unidades:", poco_stock)
    print("Total de unidades:", sum(stock.values()))