nomes = ["Ana", "Bruno", "Carla", "Daniel", "Eduardo", "Fernanda", "Gabriel", "Helena"]

nome = [
    "Ana",
    "Bruno",
    "Carla",
]

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(nomes)
#imprimindo fatias da lista.
print(nomes[1:4])
print(nome[1])
print(nome[0] , nome[2]) 
print(numeros)  

#imprimir o último elemento da lista
print(nomes[-1])
print(nomes[-2])
print(nomes[-3:])

#altera o valor de um elemento da lista
nomes[0]= "Mario"
print(nomes)    

print(nomes.index("Gabriel"))
print(nomes.count("Beatriz"))  #retorna 0, pois Beatriz não está na lista 

nomes.append("Isabela")  #adiciona um elemento no final da lista
print(nomes)

nomes.insert(1, "Beatriz")  #adiciona um elemento na posição desejada       
print(nomes)    

#junta as listas   
nova_lista = nomes + numeros 
print(nova_lista)   

nomes.remove("Daniel")  #remove o elemento desejado da lista
print(nomes)    

nomes.pop()  #remove o último elemento da lista
print(nomes)    

#omes.clear()  #remove todos os elementos da lista

  
#reverte a ordem dos elementos da lista
nomes.reverse()  
print(nomes)    

nomes.sort()  #ordena os elementos da lista em ordem alfabética
print(nomes)

print(len(nomes))  #retorna o tamanho da lista  
print(len(numeros))
print(max(numeros))  #retorna o maior valor da lista 
print(sum(numeros))  #retorna a soma dos valores da lista      