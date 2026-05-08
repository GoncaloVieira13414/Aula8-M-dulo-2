from tkinter import *
from tkinter import messagebox
import os,time

#gui= Tk() nome, data e pais
agenda = "agenda.txt"
if not os.path.exists("Aula7/agenda.txt"):
    with open(agenda, "w") as file:
        file.write("")


tela = Tk()
tela.geometry("500x500+900+100")

label_nome= Label(tela, text="Nome:")
label_nome.grid(column=1,row=3,padx=20,pady=20)
nome = Entry(tela, text="")
nome.grid(column=1, row=1, padx= 20, pady=20)

label_idade= Label(tela, text="Morada:")
label_idade.grid(column=1,row=3,padx=20,pady=20)
idade = Entry(tela, text="")
idade.grid(column=1, row=2, padx= 20, pady=20)

label_morada= Label(tela, text="Idade:")
label_morada.grid(column=1,row=3,padx=20,pady=20)
morada = Entry(tela, text="")
morada.grid(column=1, row=3, padx= 20, pady=20)

def adicionar_info():
    nome2 = nome.get()
    idade2 = idade.get()
    morada2 = morada.get
    print(nome2)

    with open(agenda, "w") as a:
        a.write(nome2 + "\n")
        a.write(idade2 + "\n")
        a.write(morada2)
    nome.delete("0", "end")
    idade.delete("0", "end")
    morada.delete("0", "end")


def pesquisar_info():
    info = nome.get()

    with open(agenda, "r") as a:
        for linha in a:
            if info.lower() in linha.lower():
                nome_pessoa= linha.strip()
                idade_pessoa= a.readline()
                morada_pessoa=a.readline()

                n_p = Label(tela, text=nome_pessoa)
                n_p.grid(column=2, row=4, padx=20, pady=20)

                i_p = Label(tela, text=idade_pessoa)
                i_p.grid(column=2, row=5, padx=20, pady=20)

                m_p = Label(tela, text=morada_pessoa)
                m_p.grid(column=2, row=6, padx=20, pady=20)
                print("aa")



add_info = Button(tela, text="Adicionar informação", command= adicionar_info)
add_info.grid(column=1, row=4, padx=20, pady=20)

add_info = Button(tela, text="Pesquisar informação", command= pesquisar_info)
add_info.grid(column=2, row=4, padx=20, pady=20)


tela.mainloop()
