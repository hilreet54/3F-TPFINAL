import random
import string

 

def solicitar_largo_clave():
    # Solicita al usuario el largo de la contraseña 
    # Valida que sea un número entero 
    
    while True:
        largo = input(" ► Ingrese la longitud deseada para la contraseña: ")

        if largo.isdigit():

            largo_clave= int(largo)

            if largo_clave > 0:
                return largo_clave
            else:        
                print("La longitud debe ser mayor a 0.")

        else:
            print("Error: debe ingresar un numero entero.")

def generar_password(opcion, longitud):
    # Genera la contraseña combinando los caracteres según la opción seleccionada.
    # La opción 4 garantiza obligatoriamente la presencia de letras, números y símbolos.

    password = ""

    letras = string.ascii_letters
    numeros = string.digits
    simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    match opcion:

        case "1":
            caracteres = letras
            password = "".join(random.choice(caracteres) for _ in range(longitud))
            return password
        
        case "2":
            caracteres = numeros
            password = "".join(random.choice(caracteres) for _ in range(longitud))
            return password
        
        case "3":
            caracteres = letras + numeros

            while True:
                    password = "".join(random.choice(caracteres) for _ in range(longitud))
            
                    # verifica que haya al menos un elemento de cada grupo obligatorio
                    tiene_letra = any(c in letras for c in password)
                    tiene_numero = any(c in numeros for c in password)
            
                    if tiene_letra and tiene_numero:
                        return password

        
        case "4":
           
            # valida si la contraseña tiene 1 o 2 caracteres se advierte que no se pueden cumplir todas las reglas
            if longitud < 3:
                print("Advertencia: Con una longitud menor a 3 caracteres no se puede garantizar la inclusión de los 3 tipos.")
                return ""

            else:
                caracteres = letras + numeros + simbolos
                
                while True:
                    password = "".join(random.choice(caracteres) for _ in range(longitud))
            
                    # verifica que haya al menos un elemento de cada grupo obligatorio
                    tiene_letra = any(c in letras for c in password)
                    tiene_numero = any(c in numeros for c in password)
                    tiene_simbolo = any(c in simbolos for c in password)
            
                    if tiene_letra and tiene_numero and tiene_simbolo:
                        return password

def main():

    while True:

        print("\n  ┌------------------- WELCOME -------------------┐")
        print("        Generador de Contraseñas V0.1")
        print("  •»------------------ (•‿•) ------------------«•\n")
        print("Seleccione una de las siguientes opciones:\n")
        print("   » 1. Generar contraseña solo de Letras.")
        print("   » 2. Generar contraseña solo de números.")
        print("   » 3. Generar contraseña Letras y Números.")
        print("   » 4. Generar contraseña Letras , Números y Caracteres.")
        print("   » 0. Salir.\n")

        opcion = input(" ► Escriba la opcion seleccionada: ").strip()

        match opcion:
       
            case "1" | "2" | "3" | "4":
        
                largo_clave =  solicitar_largo_clave()
                nueva_contrasena = generar_password(opcion, largo_clave)
        
                if nueva_contrasena != "":
                    print("\n=======================================================")
                    print(f" Contraseña generada con éxito: {nueva_contrasena}")
                    print("=======================================================")
                
                input("\nPresione Enter para volver al menú principal...")
            
            case "0":
                break

            case _:
                print("\nOpción no válida. Por favor, seleccione una opción del menú (0-4).")
               

if __name__ == "__main__":
    main()

