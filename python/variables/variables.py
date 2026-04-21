print("""variables
      las variables son espacios en la memoria para  guardar informacion que puede variar entre distintos tipos de datos""")

nombre = "elias"
nombre = "rojas"

print(nombre)

numero = 10 

print(numero)

numero = 10 +1 

print(numero)

print("no es necesario agregar 10 cada vez que quieras cambiar el valor de la variable, puedes usar operadores para modificar su valor")

numero += 1

print(numero)

#esta es la forma de escribir comentarios en python, con el simbolo #, todo lo que este despues de ese simbolo sera ignorado por python, es una forma de escribir comentarios de una sola linea

'''
otra forma de escrbir "comentarios" xd en realidad no sigue siendo un string pero si no lo asignas a nada python lo ignora, pero es una forma de escribir comentarios multilinea sin tener que usar el # a cada fukin rato 
'''

print("concatenacion")

nombre = "elias"

print("hola " + nombre + " como estas?")

#sin embargo no se pueden concatenar strings con numeros, te soltar error, si quieres simular los "`" backsticks de js tienes que hacerlo de la sig forma:

print(f"hola {nombre} como estas?") 

# se le pone f para que las llaves sean interpretadas como variables, si no le pones f se imprimira literalmente "hola {nombre} como estas?" y no el valor de la variable nombre, con esta forma de escribir strings puedes poner cualquier tipo de dato dentro de las llaves, no solo strings, tambien numeros, listas, diccionarios, etc.

edad = 20
print(f"hola {nombre} tienes {edad} años")

#pero eso convierte el numero a un string dentro del texto

print("si quieres hacer que una variable ya no este declarada, usa el operador 'del'")

del edad #delete xd

#print(f"elias tiene {edad} meses")

#operadores de pertenencia
#son basicamente "funciones" como las de js para buscar caracteres en strings "in" y "not in" te devolvera un valor 

bienvenida = f"hola {nombre} como estas? eres lo maximo"

print("elias" in bienvenida)
print("gey" in bienvenida)
print("i" not in bienvenida) #marca false porque si hay una "i" en el texto
