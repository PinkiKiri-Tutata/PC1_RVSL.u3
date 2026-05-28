# Prof. Christian
# Tuplas en Python

import pyfiglet

# Generar el texto en forma de arte ASCII
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("VALENTINO")
print(Fore.GREEN + titulo + Style.RESET_ALL)
init()

# Tupla que contiene los salarios de los empleados
salarios = (5500, 6200, 4800, 7100, 5900)

# Inicializamos la suma total
total = 0

# Recorremos la tupla y sumamos cada salario
for salario in salarios:
    total += salario
    
    
print(Fore.CYAN)
# Mostramos el total acumulado
print("\n📊 Total de salarios a pagar este mes: Q", total)