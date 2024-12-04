import os
import csv
import datetime
import auxiliares.variaveis as v

# Obtém a data e a hora atuais
now = datetime.datetime.now()

def record_log(str_evento, str_descricao,str_status):    
    if os.path.exists(v.log_file):
        # Abre o arquivo CSV para escrita
        with open("log_mv.csv", "a", newline="") as csv_file:
            # Cria um objeto de CSV para gravação
            writer = csv.writer(csv_file)
            # Grava no arquivo os dados recebido na função
            writer.writerow([now.strftime("%d-%m-%Y"), now.strftime("%H:%M:%S"), str_evento, str_descricao,str_status])
            return

    # Se o arquivo não existe cria o arquivo
    with open(v.log_file, "a", newline="") as csv_file:
        # Cria um objeto de CSV para gravação
        writer = csv.writer(csv_file)
        # Grava no arquivo os dados recebido na função
        writer.writerow(["Data", "Hora", "Evento", "Descricao","Status"])
        writer.writerow([now.strftime("%d-%m-%Y"), now.strftime("%H:%M:%S"), str_evento, str_descricao, str_status])
        return