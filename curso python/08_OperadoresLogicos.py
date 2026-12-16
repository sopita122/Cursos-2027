#AND (para que este operador nos devuelva verdadero, ambos tienen que ser True; si hay al menos un False, devuelve False)
Resultado = True & True #Devolver True
Resultado2 = False & True #Devolver Falso
Resultado3 = True & False #Devolver Falso
Resultado4 = False & False #Devolver Falso

#OR (para que este operador devuelva True, basta con que al menos una condición sea verdadera)
Resultado5 = True | True #Devolver True
Resultado6 = False | True #Devolver True
Resultado7 = True | False #Devolver True
Resultado8 = False | False #Devolver Falso

#NOT (este operador invierte el valor lógico: si es True devuelve False, y si es False devuelve True)

Resultado9 = not True #Devolver Falso
Resultado10 = not False #Devolver True

print (Resultado5)
