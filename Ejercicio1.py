# Prof. Christian
# Tuplas en Python

import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console

init()
titulo = pyfiglet.figlet_format("Raymundo")
print(Fore.CYAN + titulo + Style.RESET_ALL)
console = Console()

# Creamos una tupla con los nombres de empleados autorizados
empleados_autorizados = ("Ana", "Carlos", "Luis", "Marta", "Sofía")

print(Fore.CYAN)
print("🔐 Verificación de acceso al sistema")

# Solicitamos el nombre del usuario
print(Fore.MAGENTA)
nombre = input("Ingrese su nombre: ")

# Verificamos si el nombre está dentro de la tupla
if nombre in empleados_autorizados:
    # Si está, damos acceso
    print(f"✅ Acceso concedido a {nombre}")
else:
    # Si no está, denegamos acceso
    print("❌ Acceso denegado. Usuario no autorizado.")