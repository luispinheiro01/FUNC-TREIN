def media():
    soma = 0
    for i in range(3):
        numero = float(input(f"Digite o {i+1}º número: "))
        soma += numero
    resultado = soma / 3
    return resultado

media_calculada = media()
print("A média é:", media_calculada)
