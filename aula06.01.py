#try tentar
#except exceto
#finally finalmente

while True:
    try:
        num1 = int(input("Digite o primeiro número: "))
        num2 = int(input("Digite o segundo número: "))
        div = num1 / num2
        print(f"A divisão é {div}.\n")
    
    #mostrando como capturar diferentes tipos de exceções, cada uma com uma mensagem diferente,quando da um erro. 
    except ValueError:
        print("Verifique os valores digitados. Só são aceitos números inteiros.\n")
    except ZeroDivisionError:
        print("Não é possível dividir um número por zero.\n")
    except :
        print("Ocorreu um erro inesperado.\n")
