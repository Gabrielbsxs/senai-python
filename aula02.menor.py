idade= int(input("Digite sua idade: "))

if idade <= 12 :
    print(f"Sua idade é {idade} anos")
    print("você é menor de idade!")

elif idade <= 18 :
    print(f"Sua idade é {idade} anos")
    print("você é um adolecente!")

else :
   print(f"Sua idade é {idade} anos")
   print("você é um adulto!")