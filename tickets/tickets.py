

# desarrollo TP - final - tickets

import sys
import random
import json
import os

# Nombre del archivo donde se guardaran los datos de forma permanente
ARCHIVO_TICKETS = "tickets.json"

# Diccionario global para almacenar los tickets en memoria --> tickets_almacenados 

def cargar_datos():
    # Carga los tickets desde el archivo JSON si existe

    global tickets_almacenados
    if os.path.exists(ARCHIVO_TICKETS):
        try:
            with open(ARCHIVO_TICKETS, 'r', encoding='utf-8') as f:

                datos_crudos = json.load(f)
                tickets_almacenados = {int(k): v for k, v in datos_crudos.items()}
 
        except (json.JSONDecodeError, ValueError):
            # Si el archivo esta corrupto o vacio, creo un diccionario vacio
            tickets_almacenados = {}
    else:
        tickets_almacenados = {}


def ingresar_informacion(texto_entrada, max_caracteres=None):
    
     while True:
        campo = input(texto_entrada).strip()
        
        if campo:

            if max_caracteres and len(campo) > max_caracteres:
                print(f"El maximo permitido es de {max_caracteres} caracteres.")
                print(f"(Su texto actual tiene {len(campo)} caracteres).")
            
            else:
                return campo
        
        else:
            print("Este campo es obligatorio. Por favor, ingrese la informacion.")


def generar_numero_ticket():
    #Genera un numero aleatorio unico entre 1 y 9999.
    while True:
        numero = random.randint(1, 9999)
        if numero not in tickets_almacenados:
            return numero

def guardar_datos():
    #Guarda la info recolectada en el diccionario en el archivo jason
    
    f = open("tickets.json", "w", encoding="utf-8")
    json.dump(tickets_almacenados, f, ensure_ascii=False, indent=4)
    f.close()

            
def alta_ticket(nombre, sector, asunto, mensaje):

    # Crea un nuevo ticket, lo almacena en memoria, lo guarda en el archivo y devuelve nro de ticket
    num_ticket = generar_numero_ticket()
    tickets_almacenados[num_ticket] = {
        'nombre': nombre,
        'sector': sector,
        'asunto': asunto,
        'mensaje': mensaje
    }
    # persito en el json la info del ticket 
    guardar_datos()
    return num_ticket

def opcion_alta_ticket():
    while True:
        print("\nIngrese los datos para Generar un nuevo Ticket")
        

        # agregue limite de caracteres para los campos 
        nombre = ingresar_informacion("Ingrese su Nombre: ", max_caracteres=40)
        sector = ingresar_informacion("Ingrese su Sector: ", max_caracteres=20)
        asunto = ingresar_informacion("Ingrese Asunto: ", max_caracteres=100)
        mensaje = ingresar_informacion("Ingrese un Mensaje: ", max_caracteres=800)
        
        
        num_ticket = alta_ticket(nombre, sector, asunto, mensaje)
        
        # Pantalla con la informacion del ticket generado
        print("\n=======================================================")
        print("            Se genero el siguiente Ticket")
        print("=======================================================")
        print(f"   Su nombre: {nombre}      Nro Ticket: {num_ticket}")
        print(f"   Sector: {sector}")
        print(f"   Asunto: {asunto}")
        print(f"\n   Mensaje: {mensaje}")
        print("\n            Recordar su numero de Ticket")
        print("=======================================================")
        
        # Consulta si se sigue con otra alta de ticket
        opcion = input("Desea generar un nuevo Ticket? (s/n): ").strip().lower()
        if opcion != 's':
            break


def obtener_ticket(numero_ticket):

    # Busca el ticket pedido y devuelve el diccionario o None si no existe
    
    return tickets_almacenados.get(numero_ticket, None)



def opcion_leer_ticket():

    while True:
        print("\n=======================================================")
        print("                  Informacion de Tickets")
        print("=======================================================")
        
        dato = input("Ingrese el numero de ticket a consultar (entre el 1 y 9999):  ")

        # Controlar si es un numero 
        if dato.isdigit():
        
            num_buscar = int(dato)

            # Verificar si el numero esta entre el 1 y 9999
            if 1 <= num_buscar <= 9999:

                ticket = obtener_ticket(num_buscar)
                
                if ticket:
                    print("\n=======================================================")
                    print(f"   Su nombre: {ticket['nombre']}      Nro Ticket: {num_buscar}")
                    print(f"   Sector: {ticket['sector']}")
                    print(f"   Asunto: {ticket['asunto']}")
                    print(f"\n   Mensaje: {ticket['mensaje']}")
                    print("=======================================================")
                else:
                    print(f"\nEl ticket Nro {num_buscar} no existe en el sistema.")
                    print("=======================================================")
                    
                
                opcion = input("Desea Consultar otro Ticket? (s/n): ").strip().lower()
                if opcion != 's':
                    break

            else:
                print("Error: debe ingresar un numero entero entre 1 y 9999.")        

        else:
            print("Error: debe ingresar un numero entero.")


def main():

        #  carga los datos de tickets a la memoria si ya existe archivo anteriormente creado 
    cargar_datos()

    control = True

    while control:
        
        print("\n      Hola bienvenido al sistema de Ticktes\n")
        print("1 - Generar un Nuevo Ticket")
        print("2 - Leer un Ticket")
        print("3 - Salir")

        opcion = input("Seleccione: ").strip()
        
        match opcion:

            case '1':
                opcion_alta_ticket()

            case '2':
                opcion_leer_ticket()

            case '3':
                confirmar = input("Esta seguro que desea salir? (s/n): ").strip().lower()
                
                if confirmar == 's':
                    control= False
                        
            case _:
                print("\n Opcion no valida. Intente nuevamente.")

if __name__ == "__main__":
    main()


