#Nombre : berenice guadalupe cahuich maldonado
#NOMBRE DE PROGRAMA: leer un numero y escribir el valor absoluto del mismo 
#Fecha :26/04/2026

#ENTRADAS
numero = float(input("Ingrese un número: "))

#PROCESO
if numero < 0:
    valor_absoluto = -numero
else:
    valor_absoluto = numero

#SALIDA
print("El valor absoluto es: ", valor_absoluto)