//crear elementos en el DOM
const title = document.createElement("h1");
const button = document.createElement("button");

//agregar texto a los elementos
button.innerText = "click";
title.innerText = "Hola Mundo";

//hacer que los elementos aparezcan en el DOM
document.body.append(title);
document.body.append(button);

const button2 = document.createElement("button");
button2.innerText = "click para interactuar con la página";
document.body.append(button2);

button2.addEventListener("click", function(){
    title.innerText = "has hecho click en el botón";
    alert("has hecho click en el botón");

})

//usar código html en JS

const user = {
    name: "Elías",
    apellido: "Rojas", 
}

const printInfoInJS = function(user){
    return   `<h1>Hola ${user.name} ${user.apellido}</h1>
    <p>Bienvenido a la página</p>
    `
}

console.log(printInfoInJS(user))

document.body.innerHTML = printInfoInJS(user)