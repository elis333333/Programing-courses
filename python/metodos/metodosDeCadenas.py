#metodos de cadenas
#estos metodos convierten las cadenas o las usan para retornar un valor diferente dependiendo del metodo que se use:

#los metodos tienen esta estructura: string + . + metodo + () 

cadena1 = "Hola,Mundo,como,estas,que,paso"
cadena2 = "hola, que tal? como estas? soy elias"

print("dir")
print(dir(cadena1))
#este no es un metodo como tal, es una funcion al que se le mete como parametro el texo y retorna todos los metodos que se le puede aplicar a dicho string.

print("upper")
print(cadena1.upper())
#convierte el string a mayuscula

print("lower")
print(cadena1.lower())
#convierte el string a minuscula 

print("capitalize")
print(cadena2.capitalize())
#convierte el primer caracter de cada palabra en mayuscula

print("find")
print(cadena2.find("elias"))

#a este metodo que se le inserta un parametro busca como su nombre indica en el string el string que se ponga como parametro, y retorna la posicion como si fuera una lista, si dividimos el texto para  que sea como una lista: [h,o,l,a,,,q,u,e,t,a,l,?,c,o,m,o,e,s,t,a,s,?,s,o,y,e,l,i,a,s] retornara el indice 31 que es donde inicia el string que buscamos *recuerda que iniciamos desde el 0 y tambien cuenta los espacios como caracteres. y si no se encuentra retorna -1.

print("index")
print(cadena2.index("e"))

#esta funcion hace exactamnete lo mismo solo que si no encuentra el caracter o palabra que se esta buecando retornara un error.

print("count")
print(cadena2.count("o"))

#retorna el numero de ocurrencias que hay de un caracter o palabra en el string, en este caso hay 3 o's en el texto.

print("len")
print(len(cadena2))

#esta no es un metodo, es una funcion que retorna el numero de caracteres que hay en el string, en este caso hay 44 caracteres contando los espacios.

print("startswith")
print(cadena2.startswith("hola"))
#retorna un valor booleano dependiendo de si el string inicia con el texto que se le inserta como parametro, en este caso retorna True porque el string inicia con "hola"

print("endswith")
print(cadena2.endswith("elias"))
#retorna un valor booleano dependiendo de si el string termina con el texto que se le inserta como parametro, en este caso retorna True porque el string termina con "elias"

print("replace")
print(cadena2.replace("elias","christian"))

#esta funcion reemplaza una cadena por otra, en el primer parametro se pone la cadena a reemplazar y el segundo sera el que lo reemplace pero si no lo encuentra devolvera la cadena original

print("split")
print(cadena1.split(","))

#separa la cadena en funcion del parametro que metamos, y nos devuelve una lista con la cadena separada por dicho parametro. como el parametro es una coma separa la cadena entodas las comas que hay y nos devuelve la lista con la cadena separada.