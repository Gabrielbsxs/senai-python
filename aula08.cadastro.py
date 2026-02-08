import customtkinter as ctk
import sqlite3 as sql

#Função para coletar 
def coletar():
    nome = box_nome.get()
    nascimento = box_nascimento.get()
    cpf = box_cpf.get()
    
    if not nome or not nascimento or not cpf:
        #print("Todos os campos devem ser preenchidos.")
        msg="Todos os campos devem ser preenchidos."  
        alerta(msg)  
    else:
        print(nome,nascimento,cpf)
        #Conexão com o banco de dados
        conexao = sql.connect('aula08.clientes.db')
        cur=conexao.cursor()       
        
        #criando a tabela
        conexao = sql.connect('aula08.clientes.db')
        cur = conexao.cursor()

       #criando a tabela 
    try: 
        cur.execute("CREATE TABLE IF NOT EXISTS usuario(nome text,nascimento text,cpf text)") 
       
    except: 
        print("Tabela já existe") 
       #inserindo dados na tabela 
    cur.execute("INSERT INTO usuario(nome,nascimento,cpf)values(?,?,?)",(nome,nascimento,cpf))#serve para evitar SQL Injection,ue alguem consigo acessar seu banco de dados.
    conexao.commit() #encerrando conexao com bd e o cursos 
    cur.close() 
    conexao.close()
     
        
        #chamar função de mensagem de sucesso
    msg="Cliente cadastrado com sucesso!"
    alerta(msg)
        
def alerta(msg):
    #função para criar uma janela pop-up
    aviso = ctk.CTkToplevel()
    aviso.geometry('300x150+900+350')
    aviso.title('Aviso')
    
    lb= ctk.CTkLabel(aviso,text=msg)
    lb.pack(pady=20)
    
    btn = ctk.CTkButton(aviso,text="Fechar",command=aviso.destroy)
    btn.pack(pady=10)

def limpar():
    box_nome.delete(0,ctk.END)
    box_nascimento.delete(0,ctk.END)
    box_cpf.delete(0,ctk.END)
    
    box_nome.focus()
    
def buscar_cpf():
    cpf = box_cpf.get()

    if not cpf:
        alerta("Digite um CPF para buscar!")
        return

    resultado = ctk.CTkToplevel()
    resultado.geometry("400x250+900+350")
    resultado.title("Resultado da busca")

    box_res = ctk.CTkTextbox(resultado, width=350, height=150)
    box_res.pack(padx=10, pady=10)

    conexao = sql.connect('aula08.clientes.db')
    cur = conexao.cursor()

    cur.execute("SELECT * FROM usuario WHERE cpf = ?", (cpf,))
    dado = cur.fetchone()

    if dado:
        box_res.insert("end", f"Nome: {dado[0]}\n")
        box_res.insert("end", f"Nascimento: {dado[1]}\n")
        box_res.insert("end", f"CPF: {dado[2]}")
    else:
        box_res.insert("end", "CPF não encontrado.")

    cur.close()
    conexao.close()


def consulta():
    resultado= ctk.CTkToplevel()
    resultado.geometry("400x350+900+350")
    resultado.title("Consulta de clientes")
    
    resultado.lift()
    resultado.focus()
    resultado.grab_set()
    
    resultado.columnconfigure(0,weight=1)
    
    txt_01= ctk.CTkLabel(resultado,text="resultado da consulta:")
    txt_01.grid(row=0,column=0,padx=10,pady=10)
    
    # 🔹 CRIA PRIMEIRO O TEXTBOX
    box_res = ctk.CTkTextbox(resultado, width=350, height=200)
    box_res.grid(row=1, column=0, padx=10, pady=10)
    
    #criar consulta no banco de dados
    conexao= sql.connect('aula08.clientes.db')
    cur=conexao.cursor()
    
    #comando para buscar os dados no banco de dados (BD)
    cur.execute("SELECT * FROM usuario")
    dados=cur.fetchall()
    
    for i in dados:
        txt = (f"{i[0]} - {i[1]} - {i[2]}\n")
        box_res.insert("end",txt)
        
    cur.close()
    conexao.close()
    
    
    btn_sair= ctk.CTkButton(resultado,text="Sair", command=resultado.destroy)
    btn_sair.grid(row=2,column=0,padx=10,pady=10)   
    #conexão com o banco de dados
    

#Codigo para interface de cadastro
janela = ctk.CTk()
janela.geometry('450x400+800+250')
janela.title('Cadastro cliente')

janela.columnconfigure(0, weight=1)
janela.columnconfigure(1, weight=1)

txt_titulo = ctk.CTkLabel(janela, text='Cadastro cliente', font=('Helvetica', 26))
txt_titulo.grid(row=0, column=0, padx=10, pady=10, columnspan=2)

txt_nome = ctk.CTkLabel(janela, text='Nome:', font=('Helvetica', 18))
txt_nome.grid(row=1, column=0, padx=10, pady=10)

box_nome = ctk.CTkEntry(janela, width=200)
box_nome.grid(row=1, column=1, padx=10, pady=10)

txt_nascimento = ctk.CTkLabel(janela, text='Nascimento:', font=('Helvetica', 18))
txt_nascimento.grid(row=2, column=0, padx=10, pady=10)

box_nascimento = ctk.CTkEntry(janela, width=200)
box_nascimento.grid(row=2, column=1, padx=10, pady=10)

txt_cpf = ctk.CTkLabel(janela, text='CPF:', font=('Helvetica', 18))
txt_cpf.grid(row=3, column=0, padx=10, pady=10)

box_cpf = ctk.CTkEntry(janela, width=200)
box_cpf.grid(row=3, column=1, padx=10, pady=10)

btn_enviar = ctk.CTkButton(janela, text='Enviar',command=coletar)
btn_enviar.grid(row=4, column=0, padx=10, pady=10, columnspan=2)

btn_buscar = ctk.CTkButton(
    janela,
    text="Buscar por CPF",
    command=buscar_cpf
)
btn_buscar.grid(row=6, column=0, padx=10, pady=10, columnspan=2)


txt_saida = ctk.CTkLabel(janela, text='', font=('Helvetica', 18))
txt_saida.grid(row=5, column=0, padx=10, pady=10, columnspan=2)

btn_sair = ctk.CTkButton(janela,text='consulta',command=consulta)
btn_sair.grid(row=5,column=0,padx=10,pady=10,columnspan=2)
janela.mainloop()