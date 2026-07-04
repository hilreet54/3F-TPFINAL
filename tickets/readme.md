El desarrollo responde a la resolución de la consigna del TP Final del modulo de Tickets

Tiene las funciones para cargar y guardar información de tickes ingresado por el usuario y se persisten en el archivo tickets.json
Al iniciar el programa se carga automáticamente en un diccionario los tickets existentes. Si no hay archivo se crea el diccionario vacio.

Las opciones disponibles son ingresar y leer información. NO hay modificación 

Los nros de tickets se generan en forma random 

Los campos ingresados tienen un tope de largo
	nombre => max_caracteres=40
        sector => max_caracteres=20
        asunto => max_caracteres=100
        mensaje => max_caracteres=800

Se desarrollaron validaciones básicas e intuitivas para ayudar al usuario y mejorar su experiencia. 