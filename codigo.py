# Passo 1 entrar no sistema da empresa
# passo 2 fazer login 
# https://dlp.hashtagtreinamentos.com/python/intensivao/login
# passo 3 importar a base de dados
# passo 4 cadastrar um produto
# passo 5 repetir para todos os produtos

# usaremos bibliotecas para desafios

#pyautogui - usado para automação de mouse e teclado
  
#import pyautogui

#pyautogui.click - clicar em algum lugarMOLO000251  Logitech    Mouse1  25.95           

#pyautogui.write - escrever algo um texto   

#pyautogui.press - pressionar uma unica tecla
#pyautogui.hotkey - pressionar uma combinação de teclas

import pyautogui
import time

pyautogui.FAILSAFE = False

pyautogui.PAUSE = 2 # tempo de espera entre cada comando

#passo 1 -----------------------------------------
# abrir o navegador e digitar o site

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# digitar o site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3) 


# passo 2 -----------------------------------------
# fazer login

pyautogui.click(x=691, y=369) # clicar no campo email
time.sleep(1) 
pyautogui.write("python@gmail.com")
pyautogui.press("tab")

# pressionar a senha

pyautogui.write("admin123")
pyautogui.click(x=960, y=537) # clique no botao de login
time.sleep(2)

# passo 3 ------------------------------------
# importar a base de dados

import pandas


tabela = pandas.read_csv("produtos.csv")

print(tabela)



# passo 4 ----------------------------------------
# cadastrar produtos da tabela

for linha in tabela.index:
     # clicar no campo de código
    pyautogui.click(x=712, y=252)
    

    # pegar da tabela o valor do campo que a gente quer preencher
    codigo = str(tabela.loc[linha, "codigo"])
    # preencher o campo
    pyautogui.write(codigo)
    
    pyautogui.press("tab")
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(str(marca))

    pyautogui.press("tab")
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(str(tipo))

    pyautogui.press("tab")
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(str(tipo))

    pyautogui.press("tab")
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(str(preco_unitario))

    pyautogui.press("tab")
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(str(custo))
    obs = tabela.loc[linha, "obs"]


    if not pandas.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter")    
    # dar scroll de tudo pra cima
    pyautogui.scroll(5000)

# Passo 5: Repetir o processo de cadastro até o fim