def mostrar_temperatura(texto):
    try:
        grados = float(texto)
    except ValueError:
        print("temperatura imvalida")
    else:
        print(f"temperatura: {grados:.1f}°C")
mostrar_temperatura("22.5")
mostrar_temperatura("frio")