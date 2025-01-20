
import os
import getpass
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

list_param = {}
status = False
error = False
sw = False
msg = ''
pid = ''
call_origem =''
tipo_status = ''
BASEUSER_DIR = os.path.join('C:\\Aplicativos\BotScreen')
app_path = os.path.join(BASEUSER_DIR, 'Faturamento\localiza_pac')
log_file = os.path.join(app_path,'log','log.csv')
icon_file = os.path.join(app_path,'assets','robo_notifier.png')
driver_file = os.path.join(app_path,'chromedriver.exe')
stop_file = os.path.join(app_path,'stop.txt')
driver = None
guia_atual = None
win_title ={'menu':'MV - Tecnologia e Informação','login':'Central de Autenticação MV','form':'SOULMV'}
nome_tela_mv = ''
titulo_guia = ''
# Função singleton para o driver
_driver_instance = None

def get_driver():
    global _driver_instance
    if _driver_instance:
        # Desconecta
        _driver_instance.quit()
        _driver_instance = None
    try:
        # Configuração do serviço e opções
        service = Service(driver_file)
        service.starup_timeout = 5
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
        # Adições de teste para testar se melhora performance de resposta na conexão
        chrome_options.add_argument("--headless")  # Executar sem interface gráfica
        chrome_options.add_argument("--disable-gpu")  # Desativar GPU
        chrome_options.add_argument("--no-sandbox")  # Necessário para certos sistemas Linux
        chrome_options.add_argument("--disable-dev-shm-usage")  # Para sistemas com pouca memória compartilhada
        chrome_options.add_argument("--disable-extensions")  # Desativar extensões
        chrome_options.add_argument("--disable-popup-blocking")  # Desativar bloqueador de pop-ups        
        # Fim
        # Inicializa o driver
        _driver_instance = webdriver.Chrome(service=service, options=chrome_options,)
        return _driver_instance
    except:
        return _driver_instance



# BASEUSER_DIR = os.path.expanduser('~')
# app_path = os.path.join(BASEUSER_DIR, 'desktop\\botscreen')
# print(f'app_path: {app_path}')
# # file_xlsx = os.path.join(app_path,'envios_imatec.xlsx')
# file_log = os.path.join(app_path,'log','log.csv')
# print(f'file_log: {file_log}')
# icon_path = os.path.join(app_path,'assets','robo_notifier.png')
# print(f'icon_path: {icon_path}')
# driver_path = os.path.join(app_path,'chromedriver.exe')
# print(f'driver_path: {driver_path}')
# caminho_stop = os.path.join(app_path,'stop.txt')
# print(f'caminho_stop: {caminho_stop}')
# file_path = app_path
# usuario = getpass.getuser()
# lis = object
# # USADO PARA QUANDO FOR SETAR A PASTA DESTINO PARA DOWNLOAD
# caminho = os.path.join(app_path, 'downloads','demonstrativos')
# prefs = {'download.default_directory': caminho}
