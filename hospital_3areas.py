#Nombre : berenice guadalupe cahuich maldonado
#NOMBRE DE PROGRAMA: En un hospital existen 3 areas : Ginecologia , pediatria y traumatologia . El presupuesto anual del hospital se reparte conforme  a la siguiente tabla : area porcentaje
#Ginecologia 40% , pediatria 30% y traumatologia 30% . 
#FECHA : 26/04/2026

#ENTRADAS
presupuesto_anual = float(input("Ingrese el presupuesto anual del hospital: "))

#PROCESO
presupuesto_ginecologia = presupuesto_anual * 0.40
presupuesto_pediatria = presupuesto_anual * 0.30
presupuesto_traumatologia = presupuesto_anual * 0.30

#SALIDA
print("El presupuesto para Ginecologia es: ", presupuesto_ginecologia)
print("El presupuesto para Pediatria es: ", presupuesto_pediatria)
print("El presupuesto para Traumatologia es: ", presupuesto_traumatologia)