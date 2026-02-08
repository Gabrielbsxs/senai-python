#funções 

def mensagem(texto):
    print(texto)
    
mensagem("Olá, seja bem-vindo ao curso de Python!")
mensagem("Hoje vamos aprender sobre funções.")
mensagem("Funções são blocos de código reutilizáveis.") 
mensagem("Elas ajudam a organizar o código e torná-lo mais legível.")   
mensagem("Vamos praticar criando nossas próprias funções!") 
mensagem("Boa sorte e divirta-se programando!") 
mensagem("Fim da mensagem.")

#exemplo v2

def somar(num1, num2):
    resultado = num1 + num2
    print(f"A soma de {num1} e {num2} é: {resultado}.")
    
somar(15, 30)

#exemplo 3

def somar():
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    rsultado = num1 + num2
    print(f"A soma de {num1} e {num2} é: {rsultado}.")
 #chamando a função   
somar()

#exemplo 04 função com retorno

def area(lado1,lado2):
    total= lado1 * lado2
    return total

print("Cálculo da área de um retângulo:")
print(area(25,18))