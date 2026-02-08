import os
import time 

def inserir():
    os.system("cls") #limpar a tela
    nome = input("Digite o nome do contato: ")
    telefone = input("Digite o telefone do contato: ")
    agenda[nome] = telefone
    os.system("cls")
    print(f"Contato {nome} adicionado com sucesso.")
    time.sleep(2)
    
def num():
    print("A agenda está vazia.")
    print("Lista de contatos:")
    i = 1
    for nome, telefone in agenda.items():
        print(f"{i} - {nome}: {telefone}")
        i += 1

def alterar_telefone():
    os.system("cls") #limpar a tela   
    while True:
        nome = input("Digite o nome do contato que deseja alterar ou S para sair: ")
        if nome not in agenda:
            print("Contato não encontrado na agenda.")
        
        elif nome.lower()== 's':
            break
        else:
            tel = int(input("Digite o novo telefone do contato: "))
            agenda[nome] = tel
            break           


agenda = {}

while True:
    print("\033[94m"+"================ AGENDA TELEFONICA ============="+"\033[0m")
    print("\nEscolha a opção desejada:")
    print("1 - Inserir um contato")
    print("2 - exibir a lista de contatos")      
    print("3 - Alterar um contato existente")
    print("4 - Opção de sair dele.")
    
    escolha = input("\nDigite o número da operação ou '4' para encerrar): ")
    if escolha.lower() == '4':
        print("Encerrando a agenda. Até mais!")
        break
    
    elif escolha == '1':
        inserir()

    elif escolha == '2':
        num()
    
    elif escolha == '3':
        alterar_telefone()
        
    else:
        print("Opção inválida. Por favor, escolha uma operação válida.") 