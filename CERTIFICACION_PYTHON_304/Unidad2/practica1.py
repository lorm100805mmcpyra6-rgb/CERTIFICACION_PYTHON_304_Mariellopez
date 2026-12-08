def promedio_calificaciones(calificaciones):
    return sum(calificaciones) / 4
calificacion1=float(input("ingresa la primera calificacion"))
calificacion2=float(input("ingresa la segunda calificacion"))  
calificacion3=float(input("ingresa la tercera calificacion"))
calificacion4=float(input("ingresa la cuarta calificacion"))

print(promedio_calificaciones([calificacion1,calificacion2,calificacion3,calificacion4]))
