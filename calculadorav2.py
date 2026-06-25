# VAMOS CRIAR UMA CALCULADORA

# importando biblioteca tkinter

from tkinter import *
from tkinter import ttk

# tabela de coresS
cor1 = "#EBDFCC"
cor2 = "#FF0841"
cor3 = "#B10C43"
cor4 = "#021B2B"
cor5 = "#02031a"

# configurações da janela
janela =Tk()
janela.title("Calculadora V2")
janela.geometry("235x310")
janela.config(bg=cor5)

# criando frames
frame_tela = Frame(janela, width=235, height=50, bg=cor4)
frame_tela.grid(row=0, column=0)

frame_corpo = Frame(janela, width=235, height=268, bg=cor5)
frame_corpo.grid(row=1, column=0)

# variáveis globais
todos_valores = ""

# função para entrar valores
valor_texto = StringVar()

# criando função
def entrar_valores(event):
 global todos_valores
 todos_valores = todos_valores + str(event)
 # passando valores para tela
 valor_texto.set(todos_valores)

# função calcular
def calcular():
    global todos_valores

    try:
        resultado = eval(todos_valores)
        valor_texto.set(str(resultado))
        todos_valores = str(resultado)
    except:
        valor_texto.set("Erro")
        todos_valores = ""

# função limpar tela
def limpar_tela():
   global todos_valores
   todos_valores = ""
   valor_texto.set("")

# criando label
app_label = Label(frame_tela, textvariable=valor_texto)
app_label.place(width=235, height=85)
app_label.config(font=("Courier 18 bold"), bg=cor4, fg=cor1,
                 relief=FLAT, padx=6, justify=RIGHT, anchor="e")


# criando botões
b_c = Button(frame_corpo,
             command = limpar_tela,
             text="C", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_c.place(x=0, y=0, width=117, height=50)

b_porc = Button(frame_corpo, 
                command = lambda: entrar_valores("%"),
                text="%", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_porc.place(x=118, y=0, width=58, height=50)

b_dividir = Button(frame_corpo,
               command = lambda: entrar_valores("/"),
               text="/", bg=cor3, font=("Ivy 13 bold"), fg=cor1, relief=RAISED, overrelief=RIDGE)
b_dividir.place(x=177, y=0, width=58, height=50)

b_n7 = Button(frame_corpo,
              command = lambda: entrar_valores("7"),
              text="7", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n7.place(x=0, y=51, width=58, height=50)

b_n8 = Button(frame_corpo,
              command = lambda: entrar_valores("8"),
              text="8", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n8.place(x=59, y=51, width=58, height=50)

b_n9 = Button(frame_corpo,
              command = lambda: entrar_valores("9"),
              text="9", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n9.place(x=118, y=51, width=58, height=50)

b_multiplicar = Button(frame_corpo,
              command = lambda: entrar_valores("*"), 
              text="*", bg=cor3, font=("Ivy 13 bold"), fg=cor1, relief=RAISED, overrelief=RIDGE)
b_multiplicar.place(x=177, y=51, width=58, height=50)

b_n4 = Button(frame_corpo,
              command = lambda: entrar_valores("4"), 
              text="4", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n4.place(x=0, y=102, width=58, height=50)

b_n5 = Button(frame_corpo,
              command = lambda: entrar_valores("5"),
              text="5", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n5.place(x=59, y=102, width=58, height=50)

b_n6 = Button(frame_corpo,
              command = lambda: entrar_valores("6"),
              text="6", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n6.place(x=118, y=102, width=58, height=50)

b_subtrair = Button(frame_corpo,
              command = lambda: entrar_valores("-"), 
              text="-", bg=cor3, font=("Ivy 13 bold"), fg=cor1, relief=RAISED, overrelief=RIDGE)
b_subtrair.place(x=177, y=102, width=58, height=50)

b_n1 = Button(frame_corpo,
              command = lambda: entrar_valores("1"),
              text="1", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n1.place(x=0, y=153, width=58, height=50)

b_n2 = Button(frame_corpo,
              command = lambda: entrar_valores("2"),
              text="2", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n2.place(x=59, y=153, width=58, height=50)

b_n3 = Button(frame_corpo,
              command = lambda: entrar_valores("3"),
              text="3", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n3.place(x=118, y=153, width=58, height=50)

b_somar = Button(frame_corpo,
                command = lambda: entrar_valores("+"),
                text="+", bg=cor3, font=("Ivy 13 bold"), fg=cor1, relief=RAISED, overrelief=RIDGE)
b_somar.place(x=177, y=153, width=58, height=50)

b_n0 = Button(frame_corpo,
              command = lambda: entrar_valores("0"),
              text="0", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_n0.place(x=0, y=204, width=117, height=50)

b_virgula = Button(frame_corpo,
                   command = lambda: entrar_valores("."),
                   text=",", font=("Ivy 13 bold"), fg=cor5, relief=RAISED, overrelief=RIDGE)
b_virgula.place(x=118, y=204, width=58, height=50)

b_igual = Button(frame_corpo,
                 command = calcular,
                 text="=", bg=cor3, font=("Ivy 13 bold"), fg=cor1, relief=RAISED, overrelief=RIDGE)
b_igual.place(x=177, y=204, width=58, height=50)



janela.mainloop()