lista_nomes = []

while True:
    nome = input("Digite um nome ou 'sair' para encerrar: ")
    if nome.lower() == 'sair':
        break 
    lista_nomes.append(nome)

print("Nomes digitados:")
cont = 1
for nome in lista_nomes:
    print(f"{cont} : {nome}")
    cont += 1
  
 #alterar nome 
while True:
    op = input("Deseja alterar algum nome? (s/n): ")
    if op == 'n'or op == 'N':
        print("Nomes digitados:")
        cont = 1
        for nome in lista_nomes:
            print(f"{cont} : {nome}")
            cont += 1
        break
    
    else:
        num = int(input("Digite o número do nome que deseja alterar: "))
        nome = input("Digite o novo nome: ")
        lista_nomes[num - 1] = nome
    
        print("Nomes atualizados:") 
        cont = 1
        for nome in lista_nomes:
            print(f"{cont} : {nome}")
            cont += 1      
