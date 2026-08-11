numero = int(input("ingrese un numero decimal: "))

if numero == 0:
    print("el numero binario es: 0")
else:
    binario = ""

    while numero > 0:
        residuo = numero % 2

        if residuo == 0:
            binario = "0" + binario
        else:
            binario = "1" + binario

        numero = numero // 2

    print("el nUmero binario es:", binario)