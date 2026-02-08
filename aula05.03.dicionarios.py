#dicionario 

produto = {
     "Banana": 1.50,
    "Batata": 4.90,
    "Cebola": 3.99,
    "Tomate": 2.99,
    "Pepino": 8.90,
    "Beterraba" : [2.99, 4.99, 5.99]
}

produto[ "Alface"] = 2.99 #adicionando um novo par chave/valor ao dicionario
produto["Cebola"] = 7.99 #alterando o valor da chave cebola
produto["Beterraba"][2] = 8.99 #alterando o valor do indice 2 da chave beterraba    
print(produto["Cebola"])
print(produto["Beterraba"])

del produto ["Cebola"] #removendo o par chave/valor do dicionario

#print(produto["Beterraba"][1]) 
#print(produto.keys()) #imprime todas as chves do dicionario
#print(produto.values()) #imprime todos os valores do dicionario

numero = 1

for i, j in produto.items(): #imprime todas as chaves e valores do dicionario
    print(f"{numero} - {i}:{j}") 
    numero += 1
        