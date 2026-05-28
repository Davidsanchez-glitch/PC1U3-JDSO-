# JDSO - Ejercicio 1: Tuplas en Python

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")
print(titulo)



# Creamos una tupla con los nombres de empleados autorizados
empleados_autorizados = ("Ana", "Carlos", "Luis", "Marta", "Sofia")

# Mensaje de bienvenida al sistema
print("🔐 Verificación de acceso al sistema")

# Solicitamos el nombre del usuario
nombre = input("Ingrese su nombre: ")

# Verificamos si el nombre está dentro de la tupla
if nombre in empleados_autorizados:
    # Si está, damos acceso
    print(f"✅ Acceso concedido a {nombre}")
else:
    # Si no está, denegamos acceso
    print("❌ Acceso denegado. Usuario no autorizado.")