for texto in ("12","doce"):
    print(f"Entrada:{texto}")
try:
    numero = int(texto)
    print (f"convertido:{numero}")
except ValueError:
    print("no se como convertir")
    print("fin del intento")