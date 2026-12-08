#solicitamos el dato del cliente
cliente=input("nombre:").strip()
#solicitamos el dato cantidad
cantidad=int(input("cantidad:"))
#solicitamos el dato presio
presio=float(input("presio por unidad:"))
#calcular el subtotal
subtotal=presio*cantidad
#mostramos el subtotal
print(f"{cliente}|subtotal|{subtotal:.2f}|")
