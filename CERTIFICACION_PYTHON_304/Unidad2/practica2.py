#mariel lopez
def promedio():
    numero1= float (input("ingresa el primer numuero:"))
    numero2= float (input("ingresa el segundo numuero:"))
    numero3= float (input("ingresa el tercer numuero:"))

    promedio=(numero1+numero2+numero3)/3
    if promedio<=10:
        raise ValueError("[El promedio debe ser mayor a 10]")
        print("el promedio es:",promedio)
promedio()