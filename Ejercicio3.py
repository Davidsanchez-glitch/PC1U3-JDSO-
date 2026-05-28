# JDSO - Ejercicio 1: Tuplas en Python

import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("DAVID SANCHEZ")
print(titulo)

import pyfiglet

# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)

# Tupla que contiene los salarios de los empleados
salarios = (5500, 6200, 4800, 7100, 5900)

# Inicializamos la suma total
total = 0

# Recorremos la tupla y sumamos cada salario
for salario in salarios:
    total += salario

# Mostramos el total acumulado
print("\n📊 Total de salarios a pagar este mes: Q", total)