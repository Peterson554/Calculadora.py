from tkinter import *
import math

# Cores
color_bg = "#1e1e1e"       #Preto
color_display = "#2b2b2b"  #Cinza
color_button = "#3c3c3c"   #Cinza Escuro
color_equal = "#ac86ec"    #Roxo
color_text = "#ffffff"     #Branco

# Janela principal
janela = Tk()
janela.title("Calculadora")
janela.geometry("310x545") 
janela.config(bg=color_bg)

#Display
display = Label(
    janela,
    text="0",
    anchor="e",
    bg=color_display,
    fg=color_text,
    font=("Arial", 32),
    padx=10,
    pady=15
)
display.grid(row=0, column=0, columnspan=4, sticky="we", pady=(10, 5))

expressao = ""

#Equações
def atualizar_display(valor):
    global expressao
    if display.cget("text") == "0" and valor not in ["+", "-", "×", "÷", ","]:
        expressao = valor
    else:
        expressao += valor
    display.config(text=expressao)

def limpar():
    global expressao
    expressao = ""
    display.config(text="0")

def apagar():
    global expressao
    expressao = expressao[:-1]
    display.config(text=expressao if expressao else "0")

def calcular():
    global expressao
    try:
        conta = (
            expressao
            .replace("×", "*")
            .replace("÷", "/")
            .replace(",", ".")
            .replace("−", "-")
        )
        resultado = eval(conta)
        if isinstance(resultado, float) and resultado.is_integer():
            resultado = int(resultado)
        display.config(text=str(resultado))
        expressao = str(resultado)
    except:
        display.config(text="Erro")
        expressao = ""

def seno():
    global expressao
    try:
        valor = math.sin(math.radians(float(expressao)))
        display.config(text=str(round(valor, 6)))
        expressao = str(valor)
    except:
        display.config(text="Erro")
        expressao = ""

def cosseno():
    global expressao
    try:
        valor = math.cos(math.radians(float(expressao)))
        display.config(text=str(round(valor, 6)))
        expressao = str(valor)
    except:
        display.config(text="Erro")
        expressao = ""

def tangente():
    global expressao
    try:
        valor = math.tan(math.radians(float(expressao)))
        display.config(text=str(round(valor, 6)))
        expressao = str(valor)
    except:
        display.config(text="Erro")
        expressao = ""

def raiz():
    global expressao
    try:
        valor = math.sqrt(float(expressao))
        display.config(text=str(round(valor, 6)))
        expressao = str(valor)
    except:
        display.config(text="Erro")
        expressao = ""

def quadrado():
    global expressao
    try:
        valor = float(expressao) ** 2
        display.config(text=str(round(valor, 6)))
        expressao = str(valor)
    except:
        display.config(text="Erro")
        expressao = ""

def pi():
    global expressao
    expressao += str(round(math.pi, 8))
    display.config(text=expressao)

def mais_menos():
    global expressao
    if expressao:
        if expressao[0] == "+":
            expressao + expressao[1:]
        else:
            expressao = "+" + expressao
        display.config(text=expressao)

#Posição dos botões
botoes = [
    ["C", "⌫", "√", "x²"],
    ["Sen", "Cos", "Tang", "+"],
    ["7", "8", "9", "÷"],
    ["4", "5", "6", "×"],
    ["1", "2", "3", "−"],
    ["0.0", "0", ",", "="],
]


frame = Frame(janela, bg=color_bg)
frame.grid(row=1, column=0)

#Dinâmica dos botões
for i, linha in enumerate(botoes):
    for j, botao in enumerate(linha):

        #Função de cada botão
        if botao == "=":
            cmd = calcular
            bg_color = color_equal
        elif botao == "C":
            cmd = limpar
            bg_color = color_button
        elif botao == "⌫":
            cmd = apagar
            bg_color = color_button
        elif botao == "Sen":
            cmd = seno
            bg_color = color_button
        elif botao == "Cos":
            cmd = cosseno
            bg_color = color_button
        elif botao == "Tang":
            cmd = tangente
            bg_color = color_button
        elif botao == "√":
            cmd = raiz
            bg_color = color_button
        elif botao == "x²":
            cmd = quadrado
            bg_color = color_button
        elif botao == "π":
            cmd = pi
            bg_color = color_button
        elif botao == "+/-":
            cmd = mais_menos
            bg_color = color_button
        else:
            cmd = lambda b=botao: atualizar_display(b)
            bg_color = color_button

        # Cria o botão
        Button(
            frame,
            text=botao,
            bg=bg_color,
            fg=color_text,
            font=("Arial", 16),
            width=5,
            height=2,
            relief="flat",
            command=cmd
        ).grid(row=i, column=j, padx=4, pady=4, sticky="nsew")

# 🔄 Tornar os botões proporcionais
for i in range(len(botoes)):
    frame.rowconfigure(i, weight=1)
for j in range(4):
    frame.columnconfigure(j, weight=1)


janela.mainloop()
