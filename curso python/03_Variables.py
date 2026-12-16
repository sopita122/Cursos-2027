#espacios que se almacenan en la memoria de nuestro programa 
a = 10;
b = 23;
c = a - b;

# las variables lo que permiten es almacenar la informacion que sea util en todo el programa, para poder utilizarla en cualquier momento. a parte de ser variables modificables, es decir que podemos cambiar su valor en cualquier momento. en el caso que ponemos a = 10, y luego a = 20, el valor de a sera 20, ya que se esta redefiniendo.

d = 6;
d += 7;

print ('el resultado de la resta es:', c);
print ('el resultado de la suma es:', d);

# concatenar: esto se rrefiere a que se puede unir uno o mas valores string, es decir de texto, para poder formar una sola cadena de texto. por ejemplo: nombre = 'li xia'; apellido = 'li'; nombre_completo = nombre + ' ' + apellido; print (nombre_completo); esto nos dara como resultado li xia li.

nombre = 'li xia';
bienvenido = 'hola' + ' ' +  nombre + ' ' + 'como estas?'; # con ' ' se agrega un espacion entre  los textos 

print (bienvenido);

# segunda forma de concatenar 

nombre = 10;
bienvenido = f'hola {nombre} como estas?';  # aca se estara utilizando una funcion llamada f-string, la cual nos va a permitir concatenar de una manera mas facil y rapida, ya que no es necesario utilizar el simbolo + para unir los textos. solo se debe colocar la letra f antes de las comillas y luego colocar la variable entre llaves {}.

print (bienvenido);

# dejar de declarar una varible

nombre = 'li xia';
bienvenido = f'hola {nombre} como estas?';  
del nombre; # elimina esa variable ya declarada es decir que esta nunca se definio en el codigo. en el caso que se borre la primera variable ya definida como seria en el caso de nombre este se mostrara si es que se vuelve a ejecutar el programa, debido a que lo borre despues que se haya declarado 'bienvenido'

print (bienvenido);

#operadores de pertenencia: estos operadores consisten en
nombre = 'li xia';
bienvenido = f'hola {nombre} como estas?'; 
 
print ('hola' in bienvenido); #este in lo que hace es verificar si el valor 'hola' se encuentra dentro de la variable bienvenido

#operadores de identidad
nombre = 'li xia';
bienvenido = f'hola {nombre} como estas?'; 
 
print ('hola' not in bienvenido); # este not in lo que hace es verificar si el valor 'hola' no se encuentra dentro de la variable bienvenido. 
