def crear_archivo():
    try:
        nombre=input("ingresa tu nombre")
        grupo=input("ingresa tu grupo")
        promedio=input("ingresa tu promedio")
        with open("datos.txt", "x", encoding="utf-8") as archivo:
            archivo.write(f"nombre:{nombre} \n ")
            archivo.write(f"grupo:{grupo}\n")
            archivo.write(f"promedio:{promedio}\n")
        print("Archivo creado.")
    except FileExistsError:   
        print("El archivo ya existe.")
def leer_archivo():
    with open("datos.txt", "r", encoding="utf-8") as archivo:
     archivo.seek(0)
     for linea in archivo:
        print(linea.rstrip("\n"))
print("1.crear archivo")
print("2.leer archivo")
opcion=int(input("introduce tu opcipon(1/2)"))
if opcion==1:
    crear_archivo()
else:
    leer_archivo()
