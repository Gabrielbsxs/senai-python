import customtkinter as ctk 

# vamos criar a tela inicial 

tela = ctk.CTk(fg_color="#998FCF")

#definir o tamanho da tela wm largura por altura
tela.geometry("400x500+700+200")

#define o titulo da janela
tela.title("tela de login")

#liberar o widgets nas colunas
tela.columnconfigure(0,weight=1)

#criar funções de execução dos botões

def verificar():
    email= box_email.get()
    senha = box_senha.get()
    if not email or not senha:
        print("Por favor, preencha todos os campos.")
        txt_msg.configure(text="Por favor, preencha todos os campos.")
    elif email == "eu@gmail.com" and senha =="12345":
        print("Dados validados com sucesso!!!")
        txt_msg.configure(text="Dados validados com sucesso!!!",text_color="green")
    else:
        print("Dados inválidos! Tente novamente.", text_color="red")
        txt_msg.configure(text="Dados inválidos! Tente novamente.",text_color="red")
#colocar os wodgets na tela
txt_titulo = ctk.CTkLabel(tela,text="Faça seu Login",font=("arial",22),text_color="#0F0F0E")
txt_titulo.grid(row=0,column=0,padx= 10,pady=10)

txt_email = ctk.CTkLabel(tela,text = "Digite seu email:")
txt_email.grid(row=1,column=0,padx=100,pady=2,sticky="w")

box_email = ctk.CTkEntry(tela,width=200,placeholder_text="Digite seu email")
box_email.grid(row=2, column=0,padx=10,pady=2)

txt_senha =ctk.CTkLabel(tela,text="Digite sua senha:")
txt_senha.grid(row=3,column=0,padx=100,pady=2,sticky="w")

box_senha = ctk.CTkEntry(tela,width=200,placeholder_text="Digite sua senha",show="*")
box_senha.grid(row=4,column=0,padx=10,pady=2)

btn_enviar=ctk.CTkButton(tela,text="Enviar",width=80,command=verificar)
btn_enviar.grid(row=5,column=0,padx=10,pady=5)

txt_msg= ctk.CTkLabel(tela,text="")
txt_msg.grid(row=6,column=0,padx=10,pady=10)


# comando para deixar a tela ativa
tela.mainloop()

