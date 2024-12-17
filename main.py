from selenium.webdriver.common.by import By
from auxiliares.funcoes import espera_elemento_presente,ativar_iframe
from auxiliares.conexao import abre_conexao_oracle
from auxiliares.consulta_pac import lista_atendimentos,orcamento_pac
from auxiliares.find_window import returnHwnd,stop_process
import auxiliares.variaveis as v
from auxiliares.log_file import record_log
import ctypes
import time
import sys
import os


chrome_options = None
container = None
iframe = None


def monitora_campo():    
    nm_pac_anterior = None  
    nm_pac_anterior = None
    cd_atendimento = None    
    alerta = None
    contador_atual = 1 
    contador_anterior = 0
    # A configuração abaixo (returnHwnd) atrela o modal ao aplicativo que o executou
    # Já hwnd = None coloca o modal assima de qualquer tela.
    # hwnd = ctypes.windll.user32.GetForegroundWindow()
    
    # Verifica se o Soul MV está em execusão.
    win_title ={'menu':'Mv - Tecnologia e Informação','login':'Central de Autenticação MV','form':'SOULMV - Cent Browser'}
    for key,value in win_title.items():
        hwnd = returnHwnd(value)
        if hwnd:
            break
    
    if not hwnd:
        msg_atual('Sistema Soum MV parece não estar em execução!')
        print(f'{msg_atual}',flush=True)
        sys.exit()
        
    # Verfica se existe alguma instância do Bot e finaliza.
    process_name = 'consulta_pac_'
    stop_process(process_name)
    # Inicializa o driver se não estiver disponível    
    driver = v.get_driver()   
    msg_atual = 'inicial'
    msg_anterior = ''
    
    if driver: 
        # Verifica se deve encerrar o processo      
        if not driver:            
            msg_atual = 'Soul MV parece não estar em execução.","ROBÔ FINALIZANDO...'
            print(msg_atual)
            ctypes.windll.user32.MessageBoxW(0,"Soul MV parece não estar em execução.","ROBÔ FINALIZANDO...", 0)
            sys.exit()
               
        while True:
            # Verifica se deve encerrar o processo
            if os.path.exists(v.stop_file): 
                msg_atual('Arquivo stop.txt detectado. Finalizando a aplicação.')
                print(f'{msg_atual}',flush=True)
                break               
            
            for key,value in win_title.items():
                hwnd = returnHwnd(value)
                if hwnd:
                    break                        
            # Verifica qual a tela atual aberta Soul MV.
            match key:
                case 'menu':
                    msg_atual = 'Favor seguir para a tela de login!'
                    if msg_atual != msg_anterior:
                        msg_anterior = msg_atual
                        print(msg_atual,flush=True)
                    continue
                case 'login':
                    msg_atual = 'Favor efetuar login!'
                    if msg_atual != msg_anterior:
                        msg_anterior = msg_atual
                        print(msg_atual,flush=True)
                    continue
                case 'form':                    
                    # Força inicialização do driver
                    try:
                        driver.switch_to.default_content()
                    except:
                        msg_atual = 'Soul MV parece não estar em execução.","ROBÔ FINALIZANDO...'
                        print(msg_atual)
                        ctypes.windll.user32.MessageBoxW(hwnd,"Soul MV parece não estar em execução.","ROBÔ FINALIZANDO...", 0)                       
                        sys.exit()
                        # Verifica se o form está aberto                               
                    aba = espera_elemento_presente(driver,By.CSS_SELECTOR,'.workspace-topapp-container > ul > li a[title="Conta Hospitalar (Std)"]',1)                                                                           
                    if not aba:
                        msg_atual = 'Robô em execução, aguardando nova consulta...'
                        if msg_atual != msg_anterior:
                            msg_anterior = msg_atual
                            print(msg_atual,flush=True)
                        continue                     
                    
            if hwnd:
                try:                            
                    # Força inicialização do driver
                    driver.switch_to.default_content()
                    # Aguarda o elemento container                    
                    container = espera_elemento_presente(driver, By.CLASS_NAME, 'workspace-app-container', 1)
                    # Seleciona o segundo iframe e muda o contexto
                    iframe = container.find_elements(By.TAG_NAME, "iframe")[1]
                    driver.switch_to.frame(iframe)                                                            
                    try: 
                        cd_atendimento = espera_elemento_presente(driver,By.CSS_SELECTOR,'input[id*="cdAtendimento"][name="cdAtendimento"]',1).get_dom_attribute('value')
                    except:
                        cd_atendimento = espera_elemento_presente(driver,By.ID,'inp:cdAtendimento',1).get_dom_attribute('value')                     
                    try:                            
                        nm_pac_atual = driver.find_element(By.CSS_SELECTOR,'#regFat_dspNmPaciente span').get_dom_attribute('title')
                    except:
                        continue
                    
                    # Verifica se o nome do paciente mudou
                    if nm_pac_atual and nm_pac_atual != nm_pac_anterior:
                        nm_pac_anterior = nm_pac_atual                                                  
                        print('Abrindo conexão...!',flush=True)                                    
                        con_oracle =  abre_conexao_oracle()
                        if not con_oracle:
                            break   
                        print(f'Consultando o atendimento: {cd_atendimento}',flush=True)
                        cursor_oracle = con_oracle.cursor()                                    
                        cd_paciente = lista_atendimentos(cd_atendimento,cursor_oracle)
                        cursor_oracle = con_oracle.cursor()
                        print(f'Retornado Paciente: {nm_pac_atual} Cd_paciente: {cd_paciente}',flush=True)
                        # Consulta PAC                               
                        alerta = orcamento_pac(cd_paciente,cursor_oracle)                       
                        
                        con_oracle.close()   
                        if alerta:                            
                            msg_atual = 'PAC encontrado!'
                            print(msg_atual,flush=True)                   
                            ctypes.windll.user32.MessageBoxW(
                                hwnd, f"PACIENTE: {nm_pac_atual}\nCD PACIENTE: {cd_paciente[0]}",
                                "Alerta de PAC", 0
                            )
                            contador_atual +=1
                            msg_anterior = ''
                            #notifier.show_notifier('Atenção!', f"Paciente: {nm_pac_anterior}\nNúmero Atendimento: {cd_atendimento}") 
                            # print(f"Núm. Atendimento: {cd_atendimento} | Paciente: {nm_pac_atual} | Cd_Paciente: {cd_paciente[0]} ")
                    if contador_atual != contador_anterior:
                        msg_atual = 'Robô em execução, aguardando nova consulta...'
                        if msg_atual != msg_anterior:
                            msg_anterior = msg_atual
                            print(msg_atual,flush=True)
                    continue                     
                except:
                    if contador_atual != contador_anterior:
                        msg_atual = 'Aguardando abertura do formulário de Conta Hospitalar | Contagem: '
                        if msg_atual != msg_anterior:
                            msg_anterior = msg_atual                            
                            print(f'{msg_atual}{contador_atual}',flush=True)
                        continue 
                    nm_pac_anterior = ''
                    continue             
            else:                
                msg_atual ='Parece que o Soul MV não está em execução | Contagem: '
                print(f'{msg_atual}{contador_atual}',flush=True)
                sys.exit()
                                
        # Inicializa o driver se não estiver disponível
        driver = v.get_driver()
        if not driver:  
            if not hwnd:
                msg_atual = 'Soul MV parece não estar em execução.","ROBÔ FINALIZANDO...'
                print(msg_atual)
                ctypes.windll.user32.MessageBoxW(hwnd,"Soul MV parece não estar em execução.","ROBÔ FINALIZANDO...", 0)                
                sys.exit()
            # Pausa para reduzir o consumo de CPU   
        time.sleep(1)     

monitora_campo()