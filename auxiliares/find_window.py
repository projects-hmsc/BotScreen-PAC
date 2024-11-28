from log_file import record_log
from  pygetwindow import *
import win32process
import win32gui
#import win32con
import pyautogui
#import pywinauto
pyautogui.FAILSAFE = False


def get_window(title):

    windows = pyautogui.getWindowsWithTitle(title)
    if windows:
        for window in windows:
            print(window.title)  # Isso pode ajudar a verificar os títulos das janelas encontradas
            window.activate()  # Você pode decidir qual janela ativar com base em alguma condição
    else:
        print("Nenhuma janela encontrada.")



# Obtém Títulos e Handles das janelas
#hWnd = gw.getAllWindows()
hWnd = getAllTitles()
#title = gw.getAllTitles()
#title = gw.getAllTitles().__contains__('Sistema Benner-Saúde')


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

if (fndWindowdownload('Salvar como')):
    pyautogui.keyDown('enter')
    pyautogui.keyUp('enter')