Algoritmo "perfil_clientes"

Var
 i, idade, maior_idade, menor_idade: inteiro
 sexo: caractere
 salario,soma_salario, media: real
 cont_mulheres_3000, cont_idade_50: inteiro

Inicio
soma_salario <-0
cont_mulheres_3000 <- 0
cont_idade_50 <- 0

para i de 1 ate 20 faca
 escreva("Digite a idade:")
 leia(idade)
 
 escreva("Digite o sexo (M/F):")
 leia(sexo)
 
 escreva("Digite o salario:")
 leia(salario)
 
 //Soma dos salários
 soma_salario <- soma_salario + salario
 
 //Maior e menor idade
 se(i=1) entao
  maior_idade <- idade
  menor_idade <- idade
 senao
  se(idade > maior_idade) entao
  maior_idade <- idade
 fimse
 
  se(idade < menor_idade) entao
   menor_idade <- idade
 fimse

 //Mulheres com salário > 3000
 se(sexo = "F")e(salario > 3000) entao
  cont_mulheres_3000 <- cont_mulheres_3000+1
 fimse
 
 //idade acima de 50
 se(idade > 50) entao
  cont_idade_50 <- cont_idade_50+1
 fimse
 
 //calculos finais
 media <- soma_salario/20
 
 escreva("Media salarial:", media, "\n")
 escreva("Maior idade:", maior_idade, "\n")
 escreva("Menor idade:", menor_idade, "\n")
 escreva("Mulheres com salario > 3000:", cont_mulheres_3000, "\n")
 escreva("Percentual acima de 50 anos:", (cont_idade_50 / 20)*100,"%\n")

fimse
fimpara

Fimalgoritmo
