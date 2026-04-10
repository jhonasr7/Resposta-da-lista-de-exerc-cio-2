soma = 0
quantidade = 0
acima = 0
abaixo = 0
while  True:
    temp = float(input("Digite a temperatura (ou 999 para encerrar): "))
    if temp == 999:
        break
    quantidade += 1
    soma += temp
    if temp > 30:
        acima_30 += 1
    if temp < 15:
        abaixo_15 += 1
if quantidade > 0:
    media = soma / quantidade
else:
    media = 0
print("\nRESULTADOS:")
print("Quantidade de temperaturas:", quantidade)
print("Media das temperaturas:", media)
print("Temperaturas acima de 30°C:", acima)
print("Temperaturas abaixo de 15°C:", abaixo)