
import customtkinter as ctk

tela = ctk.CTk()
tela.geometry("450 x 350")

def calcular():
    peso = float(box_peso.get())
    altura = float(box_altura.get())
    imc = peso / altura ** 2
    print(f"Seu IMC é: {imc:.2f}")

txt_titulo = ctk.CTkLabel(tela,text="Calculadoura IMC", font=("Arial", 22))
txt_titulo.grid(row=0, column=0, padx=10, pady=10)

txt_peso = ctk.CTkLabel(tela, text="Digite seu peso (kg):")
txt_peso.grid(row=1, column=0, padx=10, pady=10)

box_peso = ctk.CTkEntry(tela, placeholder_text="Peso em kg")
box_peso.grid(row=1, column=1, padx=10, pady=10)

txt_altura = ctk.CTkLabel(tela, text="Digite sua altura (m):")
txt_altura.grid(row=2, column=0, padx=10, pady=10) 

box_altura = ctk.CTkEntry(tela, placeholder_text="Altura em metros")
box_altura.grid(row=2, column=1, padx=10, pady=10)  

btn_calcular = ctk.CTkButton(tela, text="Calcular IMC",command=calcular)
btn_calcular.grid(row=3, column=0, padx=10, pady=10)



tela.mainloop()