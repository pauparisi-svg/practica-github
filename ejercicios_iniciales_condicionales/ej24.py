"""24. Corrige los errores del siguiente código y comprueba que se ejecuta correctamente """
var = float(input("Introduce el peso: ")) 
var = float(input("Introduce la altura: ")) 
var_imc=var / var**2 
print(f"Si pesas {var} kilos y mides {var}, tu IMC es: {var_imc}")
if var_imc>25:
    print("Hay sobrepeso")
else:
    print("Estás dentro de los parámetros normales")