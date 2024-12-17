from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
#from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import auxiliares.variaveis as v
#from selenium import webdriver
import datetime
import psutil
import locale
import time
import csv
import os
import re


# Obtém a data e a hora atuais
now = datetime.datetime.now()
# Função para obter cookies do navegador
import pickle

# Ativa iframe
def ativar_iframe(driver):
    # Força inicialização do driver
    driver.switch_to.default_content()
    # Aguarda o elemento container                    
    container = espera_elemento_presente(driver, By.CLASS_NAME, 'workspace-app-container', 1)
    # Seleciona o segundo iframe e muda o contexto
    iframe = container.find_elements(By.TAG_NAME, "iframe")[1]
    driver.switch_to.frame(iframe) 
    
     


def salvar_cookies(driver, caminho_arquivo):
    # Obter cookies do navegador
    cookies = driver.get_cookies()
    
    # Salvar em um arquivo
    with open(caminho_arquivo, 'wb') as file:
        pickle.dump(cookies, file)


def carregar_cookies(driver, caminho_arquivo):
    # Carregar cookies de um arquivo
    with open(caminho_arquivo, 'rb') as file:
        cookies = pickle.load(file)
        # Descomentar para visualizar o conteúdo
        # print(cookies)
        # Adicionar cookies ao navegador
        for cookie in cookies:
            driver.add_cookie(cookie)


def iniciar_driver():
    try:
        driver = v.get_driver()
        # Verifica se o driver atual ainda é válido        
        driver.title  # Verifica se o driver está funcional
        return driver  # Reutiliza o driver
    except Exception as e:
        print(f"Erro na criação do driver: {e}. Recriando...")
        # Força a criação do driver
        v._driver_instance = None
        return v.get_driver()
           

# Verifica se o driver ainda está conectado
def driver_esta_conectado(driver):
    try:
        # Falhará se o navegador estiver desconectado
        driver.current_url
        return True
    except Exception:
        return False   
    
    
# Verifica se o elemento está presente no DOM e visivel, mas não necessáriamente na tela.
def espera_elemento_visivel(driver, by, valor, timeout):
    wait = WebDriverWait(driver, timeout)
    elemento = wait.until(EC.visibility_of_element_located((by, valor)))
    return elemento

# Verifica se o elemento está presente no DOM e visivel
def espera_elemento_presente2(driver, by, valor, timeout):
    wait = WebDriverWait(driver, timeout)
    elemento = wait.until(EC.presence_of_element_located((by, valor)))
    return elemento

# Essa propriedade verifica se um elemento está visível na página
def espera_elemento_presente(driver, by, valor, timeout):     
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            elemento = driver.find_element(by, valor)
            if elemento.is_displayed():
                v.status = True
                return elemento
        except Exception as e:            
            pass
            # v.driver = iniciar_driver()            
        time.sleep(1)
    return


def find_debugging_port_by_pid(pid):
    # Verifica todos os processos ativos
    for proc in psutil.process_iter(['pid', 'cmdline']):
        # Se o PID do processo corresponde ao PID desejado
        if proc.pid == pid:
            if proc.info['cmdline']:
                # Procura pela opção de linha de comando que especifica a porta de depuração
                for arg in proc.info['cmdline']:
                    match = re.search(r'--remote-debugging-port=(\d+)', arg)
                    if match:
                        return match.group(1)  # Retorna a porta de depuração encontrada
    return None



def find_debugging_ports_name_process(browser_name='chrome'):
    ports = []
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        if browser_name in proc.info['name'].lower():
            cmdline = proc.info['cmdline']
            if cmdline:
                for arg in cmdline:
                    match = re.search(r'--remote-debugging-port=(\d+)', arg)
                    if match:
                        ports.append(match.group(1))
    return ports


def record_log(str_evento, str_descricao, str_status):
    locaLog = os.path.join(v.base_path, 'robo', 'log_mv.csv')
    if os.path.exists(locaLog):
        # Abre o arquivo CSV para escrita
        with open("log_mv.csv", "a", newline="") as csv_file:
            # Cria um objeto de CSV para gravação
            writer = csv.writer(csv_file)
            # Grava no arquivo os dados recebido na função
            writer.writerow([now.strftime(
                "%d-%m-%Y"), now.strftime("%H:%M:%S"), str_evento, str_descricao, str_status])
            return

    # Se o arquivo não existe cria o arquivo
    with open(locaLog, "a", newline="") as csv_file:
        # Cria um objeto de CSV para gravação
        writer = csv.writer(csv_file)
        # Grava no arquivo os dados recebido na função
        writer.writerow(["Data", "Hora", "Evento", "Descricao", "Status"])
        writer.writerow([now.strftime(
            "%d-%m-%Y"), now.strftime("%H:%M:%S"), str_evento, str_descricao, str_status])
        return


def download_pdf(url, file_name):
    # URL do PDF no visualizador
    url_do_pdf = url
    # Enviar solicitação para obter o conteúdo do PDF


def verificaPastaVazia(caminho):
    result = False
    if os.listdir(caminho):
        result = True
    return result


def renomear_arquivo(old_name, new_name):
    os.rename(old_name, new_name)
    return new_name

    

def tratar_string(texto):
    # Remover caracteres especiais e substituir espaços por underscores
    texto = texto.strip()
    #texto = unic.unidecode(texto)
    texto = re.sub(r'\s+', ' ', texto)
    texto = re.sub(r'\s', '_', texto)
    texto = re.sub(r':', '', texto)
    texto = re.sub(r',', '', texto)
    texto = re.sub(r'\.', '', texto)
    texto = re.sub(r'/', '-', texto)
    texto = re.sub(r'\*', '', texto)
    #texto = unic.unidecode(texto)
    return texto


def formatMoeda(valor):
    try:
        valor = "R$ {:,.2f}".format(valor).replace(
            ".", "*").replace(",", ".").replace("*", ",")
        return valor
    except:
        try:
            # Define o locale como pt_BR.UTF-8
            locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
            # Define o número a ser formatado
            try:
                numero = float(valor.replace(',', '.'))
                valor = "R$ {:,.2f}".format(numero).replace(
                    ".", "*").replace(",", ".").replace("*", ",")
            except:
                numero = float(valor.replace(',', '.'))
                valor = "R$ {:,.2f}".format(numero).replace(
                    ".", "*").replace(",", ".").replace("*", ",")
            # Formata o número como uma string no formato de moeda
            return locale.currency(numero, grouping=True, symbol=None)
        except Exception as e:
            pass


def formatMoeda2(valor):
    try:
        valor = "R$ {:,.2f}".format(valor).replace(
            ".", "*").replace(",", ".").replace("*", ",")
        return valor
    except:
        try:
            # Define o locale como pt_BR.UTF-8
            locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
            # Define o número a ser formatado
            numero = valor
            # Formata o número como uma string no formato de moeda
            return locale.currency(numero, grouping=True, symbol=None)
        except Exception as e:
            print(e)            


