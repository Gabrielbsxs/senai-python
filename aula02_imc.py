print("******* CALCULADOR IMC *******")
peso = float(input("Qual seu peso ?"))
altura = float(input("Qual a sua altura ?"))
input("Qual seu nome ?")

imc = round(peso / altura ** altura,2)

if imc <= 18.5 :
    print(f"\nSeu IMC é {imc}, você esta abaixo do peso ideal")

elif  imc <= 24.9 :
    print(f"\nSeu IMC é {imc}, Peso ideal (PARABÉNS)")

elif imc <= 29.9 :
    print(f"\nSeu IMC é {imc}, Levemente acima do peso")

elif imc <= 34.9 :
    print(f"\nSeu IMC é {imc}, Obesidade grau 1")

elif imc <= 39.9 :
    print(f"\nSeu IMC é {imc}, Obesidade grau 2(SEVERA)")

else :
    print(f"\nSeu IMC é {imc}, Obesidade 3 (Mórbida)")