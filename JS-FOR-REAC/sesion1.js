
function hello1(){
    console.log("Hello World")
}

hello1()

function hello(){
return "hello"
}

console.log(hello())

function función(){
   return function hi(){
       return "hello world"
       }
}
console.log(función()())

function saludo(nombre){
    return "hola " + nombre
}

console.log(saludo("Elias"))
console.log(saludo("María"))

function suma(a,b){ 
    return a + b
}

console.log(suma(2,3))

function add2(x,y){
   if(y === undefined) {
   y = 0
   }
   
   if(x === undefined) {
   x = 0 
   }
   
   return x + y 
}

console.log(add2(2))

function add3(x = 0 , y = 0){
return x + y
}
console.log(add3(3))

const user = {
name: "Elías",
apellido: "Rojas",
edad: 18,

dirección: {
   país: "Perú",
   distrito: "Surco",
   dirección: "xd"
},

casado: false,

enviarMensaje: function enviarMensaje(){
return "enviando mensaje..."
},

mayorDeEdad: function esMayorDeEdad(){
if( this.edad < 18){
   return "es menor de edad"
   }else{
   return "es mayor de edad"
   }
}

}

//para acceder a los valores de las claves de un objeto se hace con la sig sintaxis

console.log(user.name)
console.log(user.casado)
console.log(user.enviarMensaje())
console.log(user.mayorDeEdad())

const name = "laptop"
const price = 3000 

/*
const newProduct = {
name: name,
price: price
}
*/
const newProduct = {
name,
price
}

console.log(newProduct.name + " " + newProduct.price) 