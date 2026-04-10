import random # Biblioteca para gera número aletorio
# Gerar um número secreto
numero_secreto = random.randint(1, 100)
tentativas = 0
print("=== JOGO DE ADIVINHAÇÃO ===")
while True:
    palpite = int(input("Digite um número entre 1 e 100: "))
    tentativas += 1
    if palpite == numero_secreto:
        print("🎉Parabéns! Você acertou!")
        break
    elif palpite < numero_secreto:
        print("🔼 O número secreto é MAIOR.")
    else:
        print("🔽 O número secreto é MENOR.")
# Avaliação do desempenho
if tentativas <= 3:
    desempenho = "Exelente"
elif tentativas <= 6:
    desempenho = "Bom"
else:
    desempenho = "Tente melhorar"
print("\nRESULTADO FINAL")
print("Numero de tentativsas:", tentativas)
print("Desemprnho:", desempenho)