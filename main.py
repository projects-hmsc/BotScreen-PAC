from selenium import webdriver
from selenium.webdriver.common.by import By
from auxiliares.funcoes import espera_elemento_presente
from auxiliares.conexao import abre_conexao_oracle
from auxiliares.consulta_pac import lista_atendimentos,orcamento_pac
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
    cd_atendimento = None    
    alerta = None
    hwnd = ctypes.windll.user32.GetForegroundWindow()
    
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
        time.sleep(0.5)

    ctypes.windll.user32.MessageBoxW(
                    hwnd, "ROBÔ FINALIZADO",
                    "BotScreen PAC", 0)
monitora_campo()



