#1- Faca um programa em Py que receba o total das vendas de cada 
#vendedor e armazenadas em um vetor. Receba tambem o percentual
#de comissao de cada vendedor e armazene-os em outro vetor.
#Receba os nomes desses vendedores e armazene os em um terceiro vetor. 
#Existem apenas dez vendedores. Calcule e mostre: 
#  a) Um relatorio com os nomes dos vendedores e os valores a receber; 
#  b) O total das vendas de todos os vendedores; 
#  c) O maior valor a receber e quem o recebera; 
#  d) O menor valor a receber e quem o recebera.

nome = []
vendas = []
comissao = []
receber = []


for contador in range (10):
    vendedor = input("Digite o nome do vendedor: ")
    nome.append(vendedor)

    venda = float(input("Digite o total de vendas: "))
    vendas.append(venda)

    percentual = float(input("Digite a comissao: "))
    comissao.append(percentual)
    break

for cont in range (10):
    valor = vendas[cont] * comissao [cont] / 100
    receber.append(valor)

total = 0
maior = receber [0]
menor = receber [0]

nome_maior = nome[0]
nome_menor = nome[0]


print("\n RELATORIO DE VENDEDORES ")
 
for i in range(10):

    print("Nome:", nome[i])
    print("Valor a receber: ", receber[i])

    total = total + vendas[i]

    
    if receber[i] > maior:
        maior = receber[i]
        nome_maior = nome[i]

    
    if receber[i] < menor:
        menor = receber[i]
        nome_menor = nome[i]

print("\n RESULTADO FINAL ")

print("Total de vendas: ", total)

print("Maior valor a receber: ", maior)
print("Vendedor: ", nome_maior)

print("Menor valor a receber: ", menor)
print("Vendedor: ", nome_menor)