
print("=== DETERMINAR O MAIOR NÚMERO ===\n")
print("Digite números inteiros (digite 0 para parar)\n")

maior = -999999999              # valor inicial bem pequeno
contador = 0

while True:
    n = int(input("Digite um número: "))
    
    if n == 0:
        break                    # encerra o loop
    
    if n > maior:
        maior = n
    
    contador += 1

if contador == 0:
    print("\nNenhum número foi digitado!")
else:
    print(f"\nO maior número digitado foi: {maior}")