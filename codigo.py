import pyautogui 
import time

#email do certificado = junqueiraeric576@gmail.com

pyautogui.PAUSE = 0.5

link = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'

#COMANDOS PARA ABRIR O NAVEGADOR
#pyautogui.press = Aperta uma tecla
#pyautogui.write = Escreve um texto
#pyautogui.click = Clica no mouse
#pyautogui.keyhold = Um comando tipo Ctrl + C 

pyautogui.press('win')
pyautogui.write('Google Chrome')
pyautogui.press('enter')

#Abrindo o site utilizado na aula
#link utilizado na aula = https://dlp.hashtagtreinamentos.com/python/intensivao/login
pyautogui.write(link)
pyautogui.press('enter')

#Existem casos onde é bom poder dar um delay para seguir pra proxima tarefa, principalmente dependendo da internet (ex: Carregar um site)
#Import da biblioteca time para poder controlar esse tempo de pausa
time.sleep(3)

pyautogui.click(x=751, y=410)
pyautogui.write('email@gmail.com')

#geralmente em todos os sites, quando existem formatos de formulários sempre que der um TAB passa pro campo de texto seguinte
pyautogui.press('tab')
pyautogui.write('safdsfadsfasfasd')
pyautogui.press('enter')

#pausa pra carregar o formulário
time.sleep(3)

import pandas 

tabela = pandas.read_csv('produtos.csv')
for linha in tabela.index:
    #codigo do produto
    pyautogui.click(x=740, y=288)
    codigo = str(tabela.loc[linha, 'codigo'])
    pyautogui.write(codigo)
    pyautogui.press('tab')

    #marca
    marca = str(tabela.loc[linha, 'marca'])
    pyautogui.write(marca)
    pyautogui.press('tab')

    #tipo
    tipo = str(tabela.loc[linha, 'tipo'])
    pyautogui.write(tipo)
    pyautogui.press('tab')

    #categoria
    categoria = str(tabela.loc[linha, 'categoria'])
    pyautogui.write(categoria)
    pyautogui.press('tab')

    #preco
    preco = str(tabela.loc[linha, 'preco_unitario']) #uso do str() para poder transformar os números em strings o pyautogui.write só lê strings
    pyautogui.write(preco)
    pyautogui.press('tab')

    #custo
    custo = str(tabela.loc[linha, 'custo'])
    pyautogui.write(custo)
    pyautogui.press('tab')

    #obs
    obs = str(tabela.loc[linha, 'obs'])
    if obs != 'nan':
        pyautogui.write('')
    pyautogui.press('tab') #passa pro botão enviar

    pyautogui.press('enter') #botão enviar

    pyautogui.scroll(5000) #valores devem ser testados, dependendo da automação
    #Nesse caso pelo formato do site pode ser qualquer número aleatório por se tratar do começo da página
    

    #pyautogui.write lê apenas STRINGS