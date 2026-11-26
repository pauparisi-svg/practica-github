""" 21. Programa que calcula una ecuación de segundo grado. Controla que el valor de la raíz 
cuadrada no de un valor negativo"""
import math
xa = float(input("introduce el valor de a: "))
xb = float(input("introduce el valor de b: "))
xc = float(input("Introduce el valor de c: "))
operación_de_dentro_de_raíz = xb**2 - 4*xa*xc
if operación_de_dentro_de_raíz < 0:
    print("La raíz no puede ser un valor negativo ")
else:
    x1 = (-xb + math.sqrt(operación_de_dentro_de_raíz)) / (2*xa)
    x2 = (-xb - math.sqrt(operación_de_dentro_de_raíz)) / (2*xa)
    print(f"El valor de x1 es: {x1} ")
    print(f"El valor de x2 es: {x2} ")