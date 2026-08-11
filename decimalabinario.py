numero = int(input("ingrese un numero decimal: "))
if numero == 0:
    binario = "0"
else:
    binario = ""

    while numero > 0:
        residuo = numero % 2
        binario = str(residuo) + binario
        numero = numero // 2

print("el numero binario es:", binario)
