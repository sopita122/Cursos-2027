""" 
Desafío: Control de Acceso al Cine VIP
Debes crear un programa en Python que decida si una persona puede entrar a una sala de cine VIP y cuánto le sobra de dinero tras pagar la entrada.

Requisitos del programa:
1. Bienvenida: Al ejecutar el archivo, debe imprimirse en pantalla el título "=== CINE VIP ===".
2. Datos de la persona (Variables y Datos Simples): Crea variables para guardar:
	• El nombre del espectador (texto).
	• Su edad (número entero).
	• El dinero que lleva en su billetera (número decimal).
	• Si tiene pase VIP (booleano: True o False).
3. Cartelera (Datos Compuestos): Crea una lista con 3 películas en cartelera y un diccionario que guarde el nombre de la sala y el precio de la entrada (por ejemplo, 2500.0).
4. Cálculo del dinero (Operadores Aritméticos): Calcula cuánto dinero le quedaría al espectador si compra la entrada (resta el precio de la entrada al dinero de su billetera) y guárdalo en una variable llamada vuelto.
5. Reglas de ingreso (Condicionales, Comparación y Operadores Lógicos):
	• Caso 1 (if): Si la persona es mayor o igual a 18 años Y (and) tiene dinero suficiente para pagar la entrada (>=), muestra un mensaje dándole la bienvenida con su nombre, dile qué película de tu lista va a ver y cuánto es su vuelto.
	• Caso 2 (elif): Si NO le alcanza el dinero PERO (or / and) tiene el pase VIP en True (y sigue siendo mayor de 18), déjalo pasar gratis y muestra un mensaje especial por ser VIP.
	• Caso 3 (else): En cualquier otro caso (es menor de edad o no tiene plata ni pase VIP), muestra un mensaje denegando el acceso.
"""