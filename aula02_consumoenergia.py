print("****** Cálculo de consumo *******")


consumo= float(input("Qual seu consumo de Energia no mês :"))

if consumo <= 100 :
    watts= consumo * 0.65

elif consumo <= 150 :
     watts= consumo * 0.70

elif consumo <= 200 :
     watts= consumo * 0.75

else:
    watts= consumo * 0.80

print(f"O valor do seu consumo em watts : {watts:0.2f}")