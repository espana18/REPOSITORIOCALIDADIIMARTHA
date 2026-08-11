binario = input("ingrese un numero binario: ")

valido = True
for digito in binario:
    if digito != "0" and digito != "1":
        valido = False
        break

if valido:
    decimal = 0
    for digito in binario:
        decimal = decimal * 2 + int(digito)

    print("el numero decimal es:", decimal)

else:
    print("error: el numero ingresado no es binario🚫")
