#if

edad = 18

if edad >= 18:
    print("Eres mayor de edad") 

if edad >= 18:
    print("Eres mayor de edad")
    
# if-else

usuario = ["elias", 1234]

if usuario[0] == "elias":
    print(f'bienvenido {usuario[0]}')
elif usuario[1] == 1234:
    print('contraseña correcta')
else:
    print(f'tu no eres {usuario[0]}')


#operadores logicos, and, or, not:

#and (ambas condiciones se deben de cumplir)

usuario = ["elias", 1234, "admin"]

if usuario[0] == "elias" and usuario[1] == 1234 and usuario[2] == "admin":
    print(f'bienvenido {usuario[0]}')
else:
    print('usuario o contraseña incorrecta')

#or (al menos una de las condiciones se debe de cumplir)

if usuario[0] == "elias" or usuario[1] == 1235 or usuario[2] == "notadmin":
    print(f'bienvenido {usuario[0]}')
else:
    print('usuario o contraseña incorrecta')

#not (niega la condicion)

if not usuario[0] == "christian":
    print(f'bienvenido {usuario[0]}')
else:
    print('usuario o contraseña incorrecta')
    
#ifs anidados 

if usuario[0] == 'elias':
    if usuario[1] == 1234:
        if usuario[2] == 'admin':
            print("yes")
        else:
            print("tu no eres admin")
    else:
        print("tu contrase;a es incorrecta")
else:
    print("no esta ese nombre de usuario")


#xd