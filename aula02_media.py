print("Média dos alunos.")

nota1= float(input("Nota da 1 prova:"))
nota2= float(input("Nota da 2 prova:"))
nota3= float(input("Nota da 3 prova:"))
nota4= float(input("Nota da 4 prova:"))

media = (nota1 + nota2 + nota3 + nota4)/4 

if media >= 5: {
    print(f"media :{media}, parabéns você foi aprovado.")
    }
else: {
    print(f"\n A sua média é : {media}. você esta reprovado")
    }