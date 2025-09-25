# digitar_chrome.py
# Este script digita automaticamente um texto no local onde o cursor está posicionado.

import pyautogui  # Biblioteca para controlar teclado e mouse
import time       # Biblioteca para pausar a execução

# Passo 1: Aviso no terminal
print("Coloque o cursor no campo de texto do Chrome. Você tem 5 segundos...")
time.sleep(5)  # Espera 5 segundos para você posicionar o cursor

# Passo 2: Texto a ser digitado (altere para o que quiser)
texto = ("O seu texto vai aqui lembre de endentalo corretamente")

# Passo 3: Digita o texto no local onde está o cursor
pyautogui.write(texto, interval=0.05)

# Passo 4: Mensagem final no terminal
print("Texto digitado com sucesso!")

# Instruções:
# 1. Instale a biblioteca pyautogui se ainda não a tiver, escreva no terminal: "pip install pyautogui"
# 2. Va ate a pasta onde voce guardou este script e o execute usando: "python digitar_chrome.py"
# 3. Coloque o cursor no campo de texto do Chrome dentro de 5 segundos.
# 4. O texto será digitado automaticamente onde o cursor estiver posicionado.
# 5. Mantenha o terminal aberto até o script terminar e não mova o cursor do campo de texto durante a execução.