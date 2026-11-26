ed = int(input("digame su edad: "))
conducir = input(" tiene el carnet de conducir? ")
cond = conducir.upper()
tarjeta = input(" tiene usted tarjeta de socio? ")
tarj = tarjeta.upper()
if ed>=18 and (cond== "S" or tarj=="S"):
    print("Puede alquilar la bicicleta")
if ed<18:
    print("No puedes alquilar: edad insuficiente")
if (cond and tarj) == "N":
    print(" No puedes alquilar: no cumple los requisitos")