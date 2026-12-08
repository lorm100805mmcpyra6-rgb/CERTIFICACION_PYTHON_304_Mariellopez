"""GENERANDO UNA EXCEPCIÓN"""

def convertir(texto):
    try:
        return int(texto)
    except ValueError as error:
        print("Error: debes introducir un número.")
        print(error)

print(convertir("ocho"))
