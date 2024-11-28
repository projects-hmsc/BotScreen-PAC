from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
#from helium import start_chrome,scroll_down,find_all
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions.wheel_input import ScrollOrigin
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from auxiliares.funcoes import espera_elemento_presente
from urllib.parse import urlencode
import auxiliares.variaveis as v
import keyboard
from auxiliares import notifier
import time
import os

# Configurações para se conectar ao Chrome em execução
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
# Conectando ao Chrome em execução
driver = webdriver.Chrome(options=chrome_options)
caminho_stop = os.path.join(os.getcwd(),'stop.txt')


def monitora_campo():
    import ctypes
    nm_pac_anterior = None
    container = None
    iframe = None    
    nm_pac_anterior = None
    
    
    while True:
        # Verifica se deve encerrar o processo
        if os.path.exists(caminho_stop):
            print("Arquivo stop.txt detectado. Finalizando a aplicação.")
            break
    
        try:
            if not container:
                container = espera_elemento_presente(driver, By.CLASS_NAME, 'workspace-app-container', 2)
            if not iframe:    
                try:                        
                    iframe = container.find_elements(By.TAG_NAME, "iframe")[1]  
                    driver.switch_to.frame(iframe)
                except IndexError:
                    iframe = None  # Resetar para tentar novamente no próximo loop
                    print("Iframe não encontrado. Retentando...")     
                        
            num_atendimento = driver.find_element(By.ID,'inp:cdAtendimento').get_attribute('value')
            nm_pac_atual = driver.find_element(By.ID,'#frames16').get_attribute('title')
            
            # Verifica se o nome do paciente mudou
            if nm_pac_atual and nm_pac_atual != nm_pac_anterior:
                nm_pac_anterior = nm_pac_atual
                ctypes.windll.user32.MessageBoxW(0, f"Paciente: {nm_pac_anterior}\nNúmero Atendimento: {num_atendimento}", "Alerta", 1)
                #notifier.show_notifier('Atenção!', f"Paciente: {nm_pac_anterior}\nNúmero Atendimento: {num_atendimento}") 
                print(f"Paciente: {nm_pac_atual} | Núm. Atendimento: {num_atendimento}")
                
        except Exception as e:
            print(f"Erro no monitoramento: {e}")
            time.sleep(1)  # Aguardar antes de tentar novamente

        # Reduzir o consumo de CPU com uma pausa
        time.sleep(0.5)

    print("A aplicação foi finalizada.")
monitora_campo()


# def monitora_campo():
#     import ctypes  # Importar fora do loop
#     nm_pac_anterior = None
#     container = None
#     iframe = None

#     while True:
#         # Verifica se deve encerrar o processo
#         if os.path.exists(caminho_stop):
#             print("Arquivo stop.txt detectado. Finalizando a aplicação.")
#             break

#         try:
#             # Obter o container e o iframe apenas se ainda não estiverem definidos
#             if not container:
#                 container = espera_elemento_presente(driver, By.CLASS_NAME, 'workspace-app-container', 2)

#             if not iframe:
#                 try:
#                     iframe = container.find_elements(By.TAG_NAME, "iframe")[1]
#                     driver.switch_to.frame(iframe)
#                 except IndexError:
#                     iframe = None  # Resetar para tentar novamente no próximo loop
#                     print("Iframe não encontrado. Retentando...")

#             # Captura os valores dos campos
#             num_atendimento = driver.find_element(By.ID, 'inp:cdAtendimento').get_attribute('value')
#             nm_pac_atual = driver.find_element(By.ID, '#frames16').get_attribute('title')

#             # Verifica se o nome do paciente mudou
#             if nm_pac_atual and nm_pac_atual != nm_pac_anterior:
#                 nm_pac_anterior = nm_pac_atual
#                 ctypes.windll.user32.MessageBoxW(0, f"Paciente: {nm_pac_anterior}\nNúmero Atendimento: {num_atendimento}", "Alerta", 1)
#                 print(f"Paciente: {nm_pac_atual} | Núm. Atendimento: {num_atendimento}")

#         except Exception as e:
#             print(f"Erro no monitoramento: {e}")
#             time.sleep(1)  # Aguardar antes de tentar novamente

#         # Reduzir o consumo de CPU com uma pausa
#         time.sleep(0.5)

#     print("A aplicação foi finalizada.")

# monitora_campo()

