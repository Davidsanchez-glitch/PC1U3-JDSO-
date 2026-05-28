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

# Definimos tuplas con los nombres de empleados presentes por día
lunes = ("Ana", "Luis", "Carlos")
martes = ("Ana", "Sofia", "Luis")
miercoles = ("Carlos", "Luis", "Marta")
jueves = ("Ana", "Carlos", "Sofia")
viernes = ("Luis", "Marta", "Sofia")

# Solicitamos al usuario el nombre del empleado a revisar
nombre = input("\n🗓️ Ingrese el nombre del empleado para revisar su asistencia: ")

# Inicializamos el contador de días presente
presente = 0

# Verificamos si el empleado estuvo presente cada día
if nombre in lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1

# Mostramos cuántos días asistió el empleado
print(f"📝 {nombre} asistió {presente} días esta semana.")