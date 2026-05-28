# Prof. Christian
# Tuplas en Python

import pyfiglet

# Generar el texto en forma de arte ASCII
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("RAYMUNDO")
print(Fore.GREEN + titulo + Style.RESET_ALL)
init()


# Creamos una tupla de tuplas, cada una con nombre y precio de producto
productos = (("Laptop", 6500), ("Monitor", 1800), ("Teclado", 250), ("Mouse", 120))

# Mostramos título del listado
print(Fore.CYAN)
print("\n💻 Lista de productos tecnológicos disponibles:")

# Recorremos la tupla principal con un ciclo
for producto, precio in productos:
    # Imprimimos cada producto con su precio formateado
    print(f"- {producto}: Q{precio}")