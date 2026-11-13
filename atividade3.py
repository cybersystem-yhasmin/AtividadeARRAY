
#3- Em uma cidade do interior, sabe-se que de janeiro a abril de 1976 (121 dias) não ocorreu temperatura
#inferior a 15o C e nem superior a 40o C. Fazer um programa JS que determine: 
#a) A menor temperatura ocorrida 
#b) A maior temperatura ocorrida 
#c) A temperatura média do período 


temperatura =[]

for i in range (121):
    temperatura = float(input("Digite a temperatura do dia: "))
    if 15 <= temperatura <= 40:
        temperatura.append(temperatura)

    menor_temp = min(temperatura)
    maior_temp = max(temperatura)
    media_temp = sum(temperatura) / len(temperatura)

print("A menor temperatura ocorrida  foi : ", menor_temp)
print("A maior temperatura ocorrida  foi : ", maior_temp)
print("A temperatura média do período foi : ", media_temp)