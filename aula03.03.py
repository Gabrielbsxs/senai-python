print("\nEscolha o sabor da pizza :")
print("1-Calabresa - $42.50 ")
print("2-Napolitana - $32.50 ")
print("3-Portuguesa - $36.50 ")
print("4-Marguerita -$39.80 ")

n1 = input("Digite o número da pizza :")


if n1 == "1" :
    n2 =42.50

elif n1 == "2" :
    n2 =32.50
    
elif n1 == "3":
    n2= 36.50
    
elif n1 == "4":
    n2 = 39.80
    
N3 = input("Gostaria de refrigerante ? Digite S ou N ") 

if N3 == "s" or  N3 == "S" :
    n4 = n2 + 8.90
    print(f"O valor total deu $ {n4}.")

else:
    print(f"Valor total $ {n2:.2}")