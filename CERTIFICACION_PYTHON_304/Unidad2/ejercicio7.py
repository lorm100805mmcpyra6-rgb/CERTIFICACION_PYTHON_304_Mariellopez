def calcular(presio1, presio2, presio3):
    calcular = (presio1 + presio2 + presio3)
    return calcular

def calcular_IVA(calcular):
    calcular_IVA = (calcular*0.16)
    return calcular_IVA

def ventatotal(calcular, calcular_IVA):
    ventatotal= (calcular + calcular_IVA)
    return ventatotal

def calcular(presio1, presio2, presio3):
    calcular = presio1 + presio2 + presio3
    return calcular

def calcular_IVA(calcular):
    calcular_IVA = calcular * 0.16
    return calcular_IVA

def ventatotal(calcular, calcular_IVA):
    ventatotal = calcular + calcular_IVA
    return ventatotal

calcular = calcular(400, 100, 200)
calcular_IVA = calcular_IVA(calcular)
ventatotal = ventatotal(calcular, calcular_IVA)

print("sin IVA es:", calcular)
print("con IVA es:", calcular_IVA)
print("el total a pagar:", ventatotal)