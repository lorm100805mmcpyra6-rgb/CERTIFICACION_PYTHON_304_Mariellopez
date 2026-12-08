def repartir(total, texto):
    try:
        return total / int(texto)
    except ZeroDivisionError:
        print("Debe haber al menos una persona")
    except ValueError:
        print("Debes introducir un número válido")
    return None

for entrada in ("4", "cero", "0"):
    print(repartir(12, entrada))