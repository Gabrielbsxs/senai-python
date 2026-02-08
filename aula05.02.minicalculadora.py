#calculadora simples com funções

def somar ():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    resultado = num1 + num2
    print(f"A soma de {num1} e {num2} é: {resultado}.") 

def subtrair(): 
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    resultado = num1 - num2
    print(f"A subtração de {num1} e {num2} é: {resultado}.")    

def multiplicar():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    resultado = num1 * num2
    print(f"A multiplicação de {num1} e {num2} é: {resultado}.")    

def dividir():
    while True:
        num1= float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: " ))
        if num2 == 0:
            print("Erro: Divisão por zero não é permitida. Tente novamente.")
        else:
            resultado = num1/num2
            print(f"A divisão de {num1} e {num2} é: {resultado}.")
            break

print("Mini Calculadora")
print("Escolha a operação desejada:")
print("1 - Soma")
print("2 - Subtração")      
print("3 - Multiplicação")
print("4 - Divisão")

while True:
    escolha = input("Digite o número da operação ou 'sair' para encerrar): ")
    if escolha.lower() == 'sair':
        print("Encerrando a calculadora. Até mais!")
        break
    elif escolha == '1':
        somar()
    elif escolha == '2':
        subtrair()
    elif escolha == '3':
        multiplicar()
    elif escolha == '4':
        dividir()
    else:
        print("Opção inválida. Por favor, escolha uma operação válida.")