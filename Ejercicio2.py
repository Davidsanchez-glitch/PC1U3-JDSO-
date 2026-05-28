# JDSO - Ejercicio 1: Tuplas en Python

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")
print(titulo)


# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)

# Creamos una tupla de tuplas, cada una con nombre y precio de producto
productos = (("Laptop", 6500), ("Monitor", 1800), ("Teclado", 250), ("Mouse", 120))

# Mostramos título del listado
print("\n💻 Lista de productos tecnológicos disponibles:")

# Recorremos la tupla principal con un ciclo
for producto, precio in productos:
    # Imprimimos cada producto con su precio formateado
    print(f"- {producto}: Q{precio}")