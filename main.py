from selenium.webdriver.common.by import By
from auxiliares.funcoes import espera_elemento_presente
from auxiliares.conexao import abre_conexao_oracle
from auxiliares.consulta_pac import lista_atendimentos,orcamento_pac
from auxiliares.find_window import returnHwnd,stop_process
import auxiliares.variaveis as v
from auxiliares.log_file import record_log
import ctypes
import time
import os


chrome_options = None
container = None
iframe = None


def monitora_campo():    
    nm_pac_anterior = None  
    nm_pac_anterior = None
    cd_atendimento = None    
    alerta = None
    contador = 0  
    # A configuração abaixo (returnHwnd) atrela o modal ao aplicativo que o executou
    # Já hwnd = None coloca o modal assima de qualquer tela.
    # hwnd = ctypes.windll.user32.GetForegroundWindow()
    
    # Verfica se existe alguma instância do Bot e finaliza.
    process_name = 'consulta_pac_'
    stop_process(process_name)
    # Inicializa o driver se não estiver disponível
    driver = v.get_driver()
    

    if driver:        
        if not driver:            
            ctypes.windll.user32.MessageBoxW(0,"Soul MV parece não estar em execução.","ROBÔ FINALIZANDO...", 0)
            exit()
    
        while True:
            # Verifica se deve encerrar o processo
            if os.path.exists(v.stop_file): 
                print("Arquivo stop.txt detectado. Finalizando a aplicação.")
                break                
                        
            contador +=1
            # Verifica se o Soul MV está aberto e logado.
            hwnd = returnHwnd('SOULMV - Cent Browser')
            
            if hwnd:
                try:                    
                    print(f"Robô em execução | Contagem: {contador}.") 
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
                                                
                    nm_pac_atual = driver.find_element(By.CSS_SELECTOR,'#regFat_dspNmPaciente span').get_dom_attribute('title')
                    
                    # Verifica se o nome do paciente mudou
                    if nm_pac_atual and nm_pac_atual != nm_pac_anterior:
                        nm_pac_anterior = nm_pac_atual                                     
                        con_oracle =  abre_conexao_oracle()
                        if not con_oracle:
                            break                
                        
                        cursor_oracle = con_oracle.cursor()                                    
                        cd_paciente = lista_atendimentos(cd_atendimento,cursor_oracle)
                        cursor_oracle = con_oracle.cursor()
                        # Consulta PAC                               
                        alerta = orcamento_pac(cd_paciente,cursor_oracle)
                        con_oracle.close()   
                        if alerta:
                            ctypes.windll.user32.MessageBoxW(
                                hwnd, f"PACIENTE: {nm_pac_atual}\nCD PACIENTE: {cd_paciente[0]}",
                                "Alerta de PAC", 0
                            )
                            #notifier.show_notifier('Atenção!', f"Paciente: {nm_pac_anterior}\nNúmero Atendimento: {cd_atendimento}") 
                            # print(f"Núm. Atendimento: {cd_atendimento} | Paciente: {nm_pac_atual} | Cd_Paciente: {cd_paciente[0]} ")                    
                except:
                    print(f"Aguardando abertura do formulário de Conta Hospitalar")                    
                    nm_pac_anterior = '' 
                    
            # Verifica se o Soul MV está em execução
            if not hwnd:                      
                hwnd = returnHwnd('Mv - Tecnologia e Informação')                 
                if not hwnd:
                    hwnd = returnHwnd('Central de Autenticação MV')                    
                if not hwnd:
                    hwnd = returnHwnd('SOULMV - Cent Browser')
                if not hwnd:  
                    print(f"Aguardando abertura do formulário de Conta Hospitalar")  
                
            # Inicializa o driver se não estiver disponível
            driver = v.get_driver()
            if not driver:  
                if not hwnd:
                    ctypes.windll.user32.MessageBoxW(hwnd,"Soul MV parece não estar em execução.","ROBÔ FINALIZANDO...", 0)
                    quit()
                # Pausa para reduzir o consumo de CPU   
            time.sleep(1)     

monitora_campo()