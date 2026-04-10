Algoritmo "controle_estoque"

Var
 estoque, venda: inteiro


Inicio
escreva("Digite o estoque inicial:")
leia(estoque)

enquanto (estoque > 0)faca

escreva("Digite a quantidade vendida (0 para sair):")
leia(venda)

se(venda = 0) entao
fimse

estoque <- estoque - venda

se(estoque < 10) entao
 escreva("Estoque baixo! Repor imediatamente.\n")
fimse

se(estoque <= 0) entao
 escreva("Estoque zerado.\n")
fimse

fimenquanto




Fimalgoritmo