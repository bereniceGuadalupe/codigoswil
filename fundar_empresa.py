#Nombre : berenice guadalupe cahuich maldonado
#NOMBRE DE PROGRAMA: Tres personas deciden invertir su dinero para fundar una empresa. Cada una de ellas apporta una cantidad distinta . Obtener en porcentaje que cada quien invierte con respecto a la cantidad total invertida .
#Fecha :26/04/2026

#ENTRADAS
inversion1 = float(input("Ingrese la cantidad aportada por la primera persona: "))
inversion2 = float(input("Ingrese la cantidad aportada por la segunda persona: "))
inversion3 = float(input("Ingrese la cantidad aportada por la tercera persona: "))

#PROCESO
total_inversion = inversion1 + inversion2 + inversion3
porcentaje1 = (inversion1 / total_inversion) * 100
porcentaje2 = (inversion2 / total_inversion) * 100
porcentaje3 = (inversion3 / total_inversion) * 100

#SALIDA
print("El porcentaje invertido por la primera persona es: ", porcentaje1)
print("El porcentaje invertido por la segunda persona es: ", porcentaje2)
print("El porcentaje invertido por la tercera persona es: ", porcentaje3)