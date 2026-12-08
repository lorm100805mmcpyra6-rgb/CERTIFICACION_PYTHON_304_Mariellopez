def horas(minutos):
    m=minutos%60
    h=minutos//60
    return h,m 
try:
    minutos=int(input("ingresa los minutos:"))
except ValueError:
    print("El dato no es un entero")
else:
    h,m=horas(minutos)
    print("El resultado es:",h,"horas y" ,m,"minutos")
    


