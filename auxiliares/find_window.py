from auxiliares.log_file import record_log
import  pygetwindow as gw
import win32process
import subprocess 
import win32gui
#import win32con
import pyautogui
#import pywinauto
import psutil
import time
import os



pyautogui.FAILSAFE = False
hWnd = gw.getAllTitles()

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
        record_log("fndWindow", "SoulMV não encontrado", "falha")        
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
