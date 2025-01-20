from selenium.webdriver.common.by import By
from auxiliares.log_file import record_log
import  pygetwindow as gw
import win32process
import subprocess 
import win32gui
import auxiliares.variaveis as v
#import win32con
import pyautogui
#import pywinauto
import psutil
import time
import sys
import os



pyautogui.FAILSAFE = False
hWnd = gw.getAllTitles()


# Função para verificar título sem alterar o foco
def verificar_titulo_guia_cdp(driver):
    titulos = v.win_title
    v.nome_tela_mv = ''
    v.titulo_guia = ''
    cdp_connection = None  
    cdp_connection = driver.execute_cdp_cmd("Target.getTargets", {})
    for  key,titulo in titulos.items():
        for target in cdp_connection['targetInfos']:
            # print(target['title'])
            if 'title' in target and titulo.strip().lower() in target['title'].strip().lower():
                # print(titulo)
                # print(target['title'])
                v.nome_tela_mv = key
                v.titulo_guia = titulo            
                return True
    return False


# TUDO: MOVIDO PARA UMA FUNÇÃO
    # A configuração abaixo (returnHwnd) atrela o modal ao aplicativo que o executou
    # Já hwnd = None coloca o modal assima de qualquer tela.
    # hwnd = ctypes.windll.user32.GetForegroundWindow()

    
# Verifica se o Soul MV está em execusão.
def verificarSoulEmExecucao():
    for key,value in v.win_title.items():
        hwnd = returnHwnd(value)
        if hwnd:
            return True    
    
    if not hwnd:
        # msg_atual = 'Parece que o Soul MV não está em execução!'
        # print(f'{msg_atual}',flush=True)
        return None
        
        
def start_bot():
    """Inicia o bot executável se ele ainda não estiver em execução."""
    bot_pid = is_bot_running()
    if bot_pid:
        print("Bot já em execução. Nenhuma ação necessária.")
        return None  # Bot já está rodando, nada a fazer.
    
    bot_path = os.path.expanduser(r"C:\Aplicativos\BotScreen\Faturamento\localiza_pac\consulta_pac_v1.0.0.exe")
    
    if os.path.exists(bot_path):
        print("Iniciando o bot...")
        os.startfile(bot_path)  # Executa o bot normalmente
    else:
        print("Bot não encontrado no caminho especificado.")

    
def is_bot_running():
    """Verifica se um bot com prefixo 'consulta_pac_' já está em execução."""
    bot_prefix = "consulta_pac_"
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            if proc.info['name'] and bot_prefix in proc.info['name']:
                print(f"Bot já está em execução: {proc.info['name']} (PID {proc.info['pid']}).")
                return proc.info['pid']
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return None

import psutil

def stop_process(process_name):
    try:
        for proc in psutil.process_iter(['pid', 'name', 'ppid']):
            if proc.info['name'] and {process_name} in proc.info['name']:
                bot_pid = proc.info['pid']
                parent_pid = proc.info['ppid']

                # Finaliza o processo do bot
                psutil.Process(bot_pid).terminate()
                print(f"Bot encerrado: {proc.info['name']} (PID {bot_pid})")

                # Verifica e finaliza o processo do terminal (cmd.exe)
                try:
                    parent_process = psutil.Process(parent_pid)
                    if parent_process.name() == "cmd.exe":
                        parent_process.terminate()
                        print(f"Terminal associado encerrado (PID {parent_pid}).")
                except psutil.NoSuchProcess:
                    print("Processo pai já finalizado.")
    except:
        return

         
def start_sub_process():
    """Inicia o bot executável se ele ainda não estiver em execução."""
    bot_pid = is_bot_running()
    if bot_pid:
        print("Bot já em execução. Nenhuma ação necessária.")
        return None  # Bot já está rodando, nada a fazer.

    bot_path = os.path.expanduser(r"C:\Aplicativos\BotScreen\Faturamento\localiza_pac\consulta_pac_v1.0.0.exe")
    if os.path.exists(bot_path):
        print("Iniciando o bot...")
        return subprocess.Popen(bot_path)
    else:
        print("Bot não encontrado no caminho especificado.")
        return None
    
    
def get_window(title):

    windows = pyautogui.getWindowsWithTitle(title)
    if windows:
        for window in windows:
            print(window.title)  # Isso pode ajudar a verificar os títulos das janelas encontradas
            window.activate()  # Você pode decidir qual janela ativar com base em alguma condição
    else:
        print("Nenhuma janela encontrada.")


# Obtém Títulos e Handles das janelas
def get_first_window_handle(driver,title_fragment=""):
    """
    Obtém o handle da primeira janela correspondente ao título ou navegador.
    :param title_fragment: Fragmento do título da janela para busca.
    :return: Handle da janela ou None.
    """
    #hWnd = gw.getAllWindows()
    #hWnd = gw.getAllTitles()
    #title = gw.getAllTitles()
    #title = gw.getAllTitles().__contains__('Sistema Benner-Saúde')
    try:
        title = gw.getAllTitles().__contains__(title_fragment)
        handles = driver.window_handles
        #driver.switch_to_window(handles[0])
        current_title = handles[0]
        print(type(current_title))        
        print(dir(handles))
        print(current_title.title())
        return current_title
    except:
        return False


def procuraObjetoNaGuia(driver,titulo_guia,texto_identificador):
    # Título da guia do navegador que queremos verificar
    titulo_guia = "SOULMV"
    # Texto ou ID da aba interna (li) que você deseja procurar
    texto_aba_interna = "Consulta Hospitalar (Sdt)"
    # Obter todas as guias abertas no navegador
    abas_navegador = driver.window_handles

    # Variável para verificar se encontramos a aba interna
    aba_interna_encontrada = False

    # Iterar por todas as guias do navegador
    for aba in abas_navegador:
        # Alternar para a guia
        driver.switch_to.window(aba)
        
        # Obter o título da guia atual
        titulo_atual = driver.title
        
        # Verificar se é a guia desejada (SOULMV)
        if titulo_guia in titulo_atual:
            print(f"Guia '{titulo_atual}' encontrada!")
            
            try:
                # Procurar pela aba interna (li) com o texto desejado
                aba_interna = driver.find_element(By.XPATH, f"//div/ul/li[contains(text(), '{texto_aba_interna}')]")
                
                # Se encontrada, marque como verdadeira e exiba
                aba_interna_encontrada = True
                print(f"Aba interna '{texto_aba_interna}' encontrada!")
            except:
                print(f"Aba interna '{texto_aba_interna}' não encontrada.")
            
            break

    # Exibir o resultado final
    if not aba_interna_encontrada:
        print(f"A aba interna '{texto_aba_interna}' não foi encontrada na guia '{titulo_guia}'.")

    # Fechar o navegador (se necessário)
    # driver.quit()



def fndPid(title):
    # PESQUISA UMA APLICAÇÃO PELO TÍTULO E RETORNA O PROCESSID
    # Encontrar a janela pelo título
    hwnd = win32gui.FindWindow(None, title)
    if hwnd:
        try:
            # Maximizar a janela            
            #win32gui.ShowWindow(hwnd, win32con.SW_MAXIMIZE)
            # Obter o PID do processo associado à janela
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            return pid  # Retorna o PID se a janela foi encontrada e manipulada
        except Exception as e:
            record_log("fndWindow", "Erro ao manipular a janela: " + str(e), "falha")
            return False
    else:
        record_log("fndWindow", "Janela com título não encontrada", "falha")
        return False

def returnHwnd(title):
    try:                          
        windows = pyautogui.getWindowsWithTitle(title)
        if windows:
            window = windows[0]
            return window._hWnd
        try:
            window.activate()
            return
        except:
            pass
        return window._hWnd                    
    except:               
        return None


def fndWindow(title):
    for wd in hWnd:
        #print(wd)
        #print(wd.__contains__('Central de Atendimento - Usuário'))
        if wd.__contains__(title):           
            try:                          
                wd1 = pyautogui.getWindowsWithTitle(title)[0]
                try:
                    wd1.activate()
                except:
                    pass
                return                      
            except:
                record_log("fndWindow", "SoulMV não encontrado", "falha")
                return False
    return False


def fndWindowdownload(title):
    for wd in hWnd:        
        if wd.__contains__(title):
            try:                 
                return True
            except:
                record_log("fndWindowdownload", "SoulMV não encontrado", "falha")
                return False
    return False

# if (fndWindowdownload('Salvar como')):
#     pyautogui.keyDown('enter')
#     pyautogui.keyUp('enter')


def monitorar_aplicacao(nome_processo_web):
    while True:
        # Verifica se o processo está em execução
        processos = [proc for proc in psutil.process_iter(['name']) if proc.info['name'] == nome_processo_web]
        
        if not processos:  # Se o processo da aplicação web não for encontrado
            print(f"Processo '{nome_processo_web}' não encontrado. Encerrando monitoramento.")
            os._exit(0)  # Finaliza o programa

        time.sleep(5)  # Aguarda 5 segundos antes de verificar novamente

def start_sub_process():
    """Inicia o bot executável se ele ainda não estiver em execução."""
    bot_pid = is_bot_running()
    if bot_pid:
        print("Bot já em execução. Nenhuma ação necessária.")
        return None  # Bot já está rodando, nada a fazer.

    bot_path = os.path.expanduser(r"C:\Aplicativos\BotScreen\Faturamento\localiza_pac\consulta_pac_v1.0.0.exe")
    if os.path.exists(bot_path):
        print("Iniciando o bot...")
        return subprocess.Popen(bot_path)
    else:
        print("Bot não encontrado no caminho especificado.")
        return None
    

# if __name__ == "__main__":
#     monitorar_aplicacao("web.exe")  # Substitua pelo nome exato do executável da aplicação web
