#25. Repite el programa número 23 pero en esta ocasión utilizando operadores lógicos.
nota = float(input("Introduce la nota: "))
if nota >= 0 and nota <= 10:
    if nota < 5:
        print(f"Has sacado un {nota}, has sacado un insuficiente")
    elif nota < 6.5:
        print(f"Has sacado un {nota}, has sacado un satisfactorio")
    elif nota < 8.6:
        print(f"Has sacado un {nota}, has sacado un notable")
    else:
        print(f"Has sacado un {nota}, has sacado un excelente")
else:
    print("La nota que has introducido no está entre 0 y 10")