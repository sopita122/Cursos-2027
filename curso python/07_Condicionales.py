# si se cumple la condicion ejecuta la parte de esa condicion en el codigo
# sino se va a cumplir la otra condicional
# 1. if-else
edad = 8

if edad >= 18:
    print ('sos mayor de edad')
else:
    print ('sos menor de edad')

# 2. else-if ()
ingreso_mensual = 100

if ingreso_mensual > 100000:
    print ("en horabuena, eres todo un ceo multimillonario sin sentimientos")
elif ingreso_mensual > 1000:
    print ('felicidades, eres todo un lamebolas')
else:
    print ('que lastima, eres todo un omega muerde almohadas...')
    
# if anidado y else if (elif)
ingreso_mensual = 80000
gasto_mensual = 81000
    
if ingreso_mensual > 10000:
    if ingreso_mensual - gasto_mensual < 0: 
        print ('amigo, vos enserio crees que cagas plata para derrocharla de esa forma, imbecil')
    elif ingreso_mensual - gasto_mensual > 3000:
        print ("amigo, te salvaste, pero controla mejor tus gastos")
    else:
        print ('y bueno, en que te andas gastando la plata pai')    
elif ingreso_mensual > 1000:
    print ('felicidades, eres todo un lame bolas')    
elif ingreso_mensual > 500:
    print ('felicidades, eres todo un lame huevos de un ceo multimillonario mitad lobo, mitad vampiro de dos metros con un paquetote de 100cm ')    
elif ingreso_mensual > 200:
    print ('felicidades, eres todo un mediocre muerto de hambre')    
else: 
    print ('que lastima, eres todo un omega muerde almohadas...')
