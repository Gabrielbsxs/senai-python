print("\n ESCOLHA UMA DAS OPÇÕES:")
print("\n 1- Gestante;")
print("2 - Idoso;")
print("3 - Cadeirante;")
print("4 - Nenhum;")

op = input("\n Digite uma das opções acima:")

if op == "1" or op == "2" or op == "3" :
   print("\n Você tem direito á fila preferencial!")

else :
    print("\nVocê não tem direito a nada !!")
    print("Vai para fila do normal!!")