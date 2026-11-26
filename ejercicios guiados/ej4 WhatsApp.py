import random 
""" en la primera linea """
ed = int(input("dime tu edad")
num = random.randint(1,100)
if ed.isdigit()== True :
    if ed >= 101 or ed <=0:
        print("Error: la edad debe de estar entre 1 y 100 años")
    if num>=1 and num<=10:
            print("Numero obtenido:",num," / ¡Premio especial! entrada gratuita")
    if num>=11 and num<=30:
            print("Numero obtenido:",num," / has conseguido un descuento del 50%")
    if num>=31 and num<=60:
            print("Numero obtenido:",num," / has conseguido un descuento del 20%")
    if num>=61 and num<=100:
            print("Numero obtenido:",num," / lo sentimos esta vez no ha conseguido ningun premio")
else:
    print("No es un valor")
