import tkinter as tk
    # Função que será executado ao clicar no botão
def somar():
    # Pega o valor digitado nas caixas
    numero1 = float(entrada1.get())
    numero2 = float(entrada2.get())
    
    # Faz a soma
    resultado = numero1 + numero2
    
    # Atualiza o texto do resultado
    resultado_texto.config(
        text=f"Resultado: {resultado}"
    )

    # Função que será executada ao clicar no botão
def subtrair():
    # Pega o valor digitado nas caixas
    numero1 = float(entrada1.get())
    numero2 = float(entrada2.get())

    # Faz a Subtração
    resultado = numero1 - numero2

    # Atualizada o texto do resultado
    resultado_texto.config(
        text=f"Resultado:  {resultado}"
    )

    # Função que será executada ao clicar no botão
def multiplicacao():
    # Pega o valor digitado nas caixas
    numero1 = float(entrada1.get())
    numero2 = float(entrada2.get())

    # Faz a Multiplicação
    resultado = numero1 * numero2

    # Atualiza o texto do resultado
    resultado_texto.config(
        text=f"Resultado: {resultado}"
    )

    # Função que será executada ao clicar no botão
def divisao():
    # Pega o valor digitado nas caixas
    numero1 = float(entrada1.get())
    numero2 = float(entrada2.get())

    # Faz a Divisão
    resultado = numero1 / numero2

    # Atualiza o texto do resultado
    resultado_texto.config(
        text=f"Resultado: {resultado}"
    )

    # Cria a janela
janela = tk.Tk()
    # Título da Janela
janela.title("Minha Calculadora")
    # Tamanho da Janela
janela.geometry("300x200")
    # Primeira caixa de texto
entrada1 = tk.Entry(janela)
entrada1.pack()
    # Segunda caixa de texto
entrada2 = tk.Entry(janela)
entrada2.pack()


    # Botão da Soma
botao = tk.Button(
        janela, 
        text="Somar",
        command=somar
)
botao.pack()

    # Botão de Substração
botao1 = tk.Button(
         janela,
         text="Subtrair",
         command=subtrair
)
botao1.pack()

    # Botão de Multiplicação
botao2 = tk.Button(
         janela,
         text="Multiplicação",
         command=multiplicacao
)
botao2.pack()

    # Botão de Divisão
botao3 = tk.Button(
         janela,
         text="Divisão",
         command=divisao
)  
botao3.pack()

    # Texto do resultado
resultado_texto = tk.Label(
        janela,
        text="Resultado: "
    )
resultado_texto.pack()

janela.mainloop()