#datos compuestos (objetos)

#list

list = ["elias", 'rojas', 18, True]

print(type(list))

#en comparacion a JS list = array 
#de esta forma podemos observar los datos individualmente:

print(list[0]) 
print(list[1])
print(list[2])
print(list[3])

list = ["elias", 'rojas', 18, False]
print(list[3])

list = ["elias", 'rojas', 18, True, 180]
print(list[4])
#se puede modificar 

usuario1 = ["elias", 'rojas', 18, True]
usuario2 = ["elias", 'rojas', 18, True]
usuario3 = ["elias", 'rojas', 18, True]

listaGeneralDeDatos = [usuario1,usuario2,usuario3]

print(listaGeneralDeDatos)

#tupla
#la diferencia de dupla y list es que la tupla no se puede modificar a diferencia list que si se puede modificar

tupla = ("elias", 'rojas', 18, True)
print(type(tupla))
print(tupla)

tupla = ("elias", 'rojas', 18, False)
print(tupla) 

#no se puede modificar la tupla, si quieres modificarla tienes que crear una nueva tupla con los valores que quieres, no puedes modificar la tupla original como en este caso pero mira que sucede si la cambias 

#tupla[3] = True

print(tupla[3])

#set (conjunto)

conjunto = {"elias", 'rojas', 18, False}
print(type(conjunto))
print(conjunto)

#a diferencia de la dupla o list, este no se accede a traves del indice, no puede tener datos repetidos y no se puede acceder tampoco, modificar pero si se puede reescribir, es decir:

conjunto1 = {'elias', 'rojas', 18, False}
conjunto1 = {'christian', 'rodriguez', 20, True} 

print(conjunto1)
#a demas dato importante, los datos no estan organizados, es decir, elias puede estar en el indice 3 por ejemplo porque literalemente no tiene indice ni orden

#dict (diccionario)
""" es como un objeto en js, tiene un nombre cada valor, se accede a traves de su nombre y no de su indice, se puede modificar y reescribir, pero no se pueden tener claves repetidas"""

diccionario = {
    "nombre": "elias",
    "apellido": 'rojas',
    "edad": 18,
    "activo": True
}

print(type(diccionario))
print(diccionario)
print(diccionario["nombre"])