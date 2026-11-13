#2- Faça um programa em Py que leia um vetor de seis elementos numéricos inteiros, 
# calcule e mostre: 
#a) A quantidade de números pares 
#b) Quais os números pares 
#c) A quantidade de números ímpares 
#d) Quais os números ímpares

elementos = [1, 2, 3, 4, 5, 6]
pares = []
ímpares = []

for numero in elementos:
    if numero % 2 == 0:
        pares.append(numero)
    else:
        ímpares.append(numero)

print("Quantidade de números pares:",(pares))
print("Números pares:", pares)
print("Quantidade de números ímpares:", len(ímpares))
print("Números ímpares:", ímpares)