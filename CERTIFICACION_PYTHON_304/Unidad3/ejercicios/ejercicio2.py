#guardar el texto"teclado"en la variable producto
producto="teclado"
#declaramos la variable presio y le asignamos 83.30
presio=83.30
#declaramos la variable total
total=presio*3
#declaramos la variable descuento
descuento=0.15
des=total*descuento
#declaramos el resultado en pantalla
print(f"{producto}:${total:.2f}")
#mostramos el resultado en pantalla con f_String y .format
print("{}:${:.2f}".format(producto,total))
print("descuento:",format(descuento,".0%"))
print("{}:${:.2f}".format(producto,des))
