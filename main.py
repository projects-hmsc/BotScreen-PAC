from selenium.webdriver.common.by import By
from auxiliares.funcoes import espera_elemento_presente,iniciar_driver
from auxiliares.conexao import abre_conexao_oracle
from auxiliares.consulta_pac import lista_atendimentos,orcamento_pac
from auxiliares.find_window import returnHwnd,start_bot,stop_bot
import auxiliares.variaveis as v
import time
import os


chrome_options = None
container = None
iframe = None
driver = None



def monitora_campo():
    import ctypes
    nm_pac_anterior = None  
    nm_pac_anterior = None
    cd_atendimento = None    
    alerta = None
    # A configuração abaixo (returnHwnd) atrela o modal ao aplicativo que o executou
    # Já hwnd = None coloca o modal assima de qualquer tela.
    # hwnd = ctypes.windll.user32.GetForegroundWindow()
    hwnd = returnHwnd('SOULMV - Cent Browser')
    
    if not hwnd is None:        
        driver = iniciar_driver()
        
        while True:
            # Verifica se deve encerrar o processo
            if os.path.exists(v.stop_file):
                try:
                    stop_bot()
                    print("Arquivo stop.txt detectado. Finalizando a aplicação.")
                    break
                except:
                    break
                    
            start_bot()   
            
            try:
                try:
                    driver.current_url
                except:
                    print('Driver não conectado')
                    driver = None              
                    time.sleep(1)
                    driver = iniciar_driver()                        
                try: 
                    cd_atendimento = espera_elemento_presente(driver,By.CSS_SELECTOR,'input[id*="cdAtendimento"][name="cdAtendimento"]',30).get_dom_attribute('value')
                except:
                    cd_atendimento = espera_elemento_presente(driver,By.ID,'inp:cdAtendimento',30).get_dom_attribute('value')                         
                nm_pac_atual = driver.find_element(By.CSS_SELECTOR,'#regFat_dspNmPaciente > span').get_dom_attribute('title')
                
                # Verifica se o nome do paciente mudou
                if nm_pac_atual and nm_pac_atual != nm_pac_anterior:
                    nm_pac_anterior = nm_pac_atual
                    # Consulta atendimento                
                    con_oracle =  abre_conexao_oracle()                 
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
                    
            except Exception as e:
                print(f"Erro no monitoramento: {e}")
                time.sleep(1)

            # Pausa para reduzir o consumo de CPU
            # time.sleep(0.5)
            time.sleep(5)
        ctypes.windll.user32.MessageBoxW(
                        hwnd, "ROBÔ FINALIZADO",
                        "BotScreen PAC", 0)

monitora_campo()



