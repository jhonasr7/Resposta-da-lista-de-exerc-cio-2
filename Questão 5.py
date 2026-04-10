# Inicialização dos contadores
votos_A = 0
votos_B = 0
votos_C = 0
votos_validos = 0

while True:
    voto = int(input("Digite seu voto (1-A, 2-B, 3-C, 0 para encerrar): "))

    if voto == 0:
        break
    elif voto == 1:
        votos_A += 1
        votos_validos += 1
    elif voto == 2:
        votos_B += 1
        votos_validos += 1
    elif voto == 3:
        votos_C += 1
        votos_validos += 1
    else:
        print("Voto inválido! Não será contabilizado.")

# Exibição dos resultados
print("\nResultado da votação:")
print(f"Candidato A: {votos_A} votos")
print(f"Candidato B: {votos_B} votos")
print(f"Candidato C: {votos_C} votos")
print(f"Total de votos válidos: {votos_validos}")

# Determinar o vencedor
if votos_A > votos_B and votos_A > votos_C:
    print("Vencedor: Candidato A")
elif votos_B > votos_A and votos_B > votos_C:
    print("Vencedor: Candidato B")
elif votos_C > votos_A and votos_C > votos_B:
    print("Vencedor: Candidato C")
else:
    print("Empate entre candidatos!")