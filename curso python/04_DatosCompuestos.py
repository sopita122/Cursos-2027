#los datos compuesto son datos que adentro tienen otros datos adentro o puede tener un dato simple, a eso se le puede llamar como una lista (matriz o array ).

# en palabras simples son un conjunto de datos que estan dentr de una sola variable aparte de que pueden ser de diferente tipo, no necesariamente tienen que ser del mismo

lista = [1,2,3,6,7];
print (lista);

# si queremos llamar a uno de los dato en la array solamente hay que poner dentro del parentesis al lado de la varible que definimos com lista unos [] y adentro se le debe colocar el numero de la posicion la cual queremos que nos muestre el valor ahi ingresado 

lista = [1,2,3,6,7];
print (lista [3]);

#tuplas: es lo mismo que una lista solo que no se puede modificar, es decir que no se le puede agregar ni quitar ningun valor, a diferencia de la lista que si se le puede agregar o quitar valores.

lista = [1,2,3,6,7];
tuplas = (1,2,3,6,7);

lista [0] = 10;

#tupla [0] = 10;

print (lista);

#conjunto (set) se usa llaves 
# este a diferencia de los otros dos, no tiene un orden fijo, es decir que son elementos desordenados a parte de que puede ser modificado (cambio de orden de los elementos) pero no se puede cambiar los valores de esos mismos elementps, como sucede con las tuplas (se puede reconstruir )

conjunto = {1,2,3,6,7};

#esto no se puede hacer
#conjunto [0] = 10;

#un conjunto no permite repetir datos, es decir que no lo va a mostrar si es que se ejecuta el programa

# diccionario (dict) es un conjunto de datos que se almacenan en pares, es decir que cada dato tiene una llave y un valor, a diferencia de los otros tres que solo tienen valores.

#estilo/estructura JSON
# los valores se muestran por nombre asociado en vez de poner print (diccionario[3]) como en los otros tres, aca se debe poner el nombre de la llave para que nos muestre el valor asociado a esa llave.
diccionario = { 
    'nombre':'li xia', # nombre = clave, li xia = valor
    'edad':19, 
    'estudia':False
};

print (diccionario ['nombre']); # [nombre]= clave 