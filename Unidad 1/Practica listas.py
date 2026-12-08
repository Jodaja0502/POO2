notas = [10,8,9,5]
print(notas)
notas.append(20)
print(notas)
print(max(notas))
notas.insert(1,10)
print(notas)
print(len(notas))
print(notas[-1])
print(sum(notas))
print(min(notas))
print(notas.remove(9))
notas = sorted(notas)
print(notas)
print(notas[2:])
print(notas[:2])
print(notas[::-1])

#tuplas

meses = (1,2,3,4,5,6,7,8,9,10,11,12)
print(meses[0])
print(meses[-1])
#mese.insert(1,2)

#diccionario

estudiante = {
    "cedula": "0751021528",
    "nombre": "Jonnathan",
    "correo": "blabla@gmail.com",
    "celular": "0962862361",
    "nota": [10,9,5,4]
}
print(estudiante["nombre"])
print(estudiante.keys())
print(estudiante.get("nombre"))

#conjuntos (set)
conjunto_a = {1,1,5,4,6,8}
conjunto_b = {1,9,6,5,4}

print(conjunto_a & conjunto_b)
print(conjunto_a | conjunto_b)