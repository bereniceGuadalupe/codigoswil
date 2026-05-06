#Nombre : berenice guadalupe cahuich maldonado
#NOMBRE DE PROGRAMA: dada una cantidad en pesos , obtener la equivalencia en dolares , asumiendo que la unidad cambiaria en su dato desconocido .
#Fecha :26/04/2026
#ENTRADAS

pesos = float(input("Ingrese la cantidad en pesos: "))
unidad_cambiaria = float(input("Ingrese la unidad cambiaria: "))

#PROCESO
dolares = pesos / unidad_cambiaria

#SALIDA
print("La cantidad en dolares es: ", dolares)