""" intetar eliminar un borrador y avisar si el archivo no existe."""
import os 
try:
    # Busca el archivo en la carpeta de trabajo e intenta eliminarlo.
    os.remove("borrador.txt")
except FileNotFoundError:
    # Si Python no encuentra el archivo, muestra este aviso.
    print("El archivo ya no existe.")