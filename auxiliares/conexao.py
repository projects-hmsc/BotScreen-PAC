import os
import cx_Oracle
#import mysql.connector
from dotenv import load_dotenv
from auxiliares.log_file import record_log
from auxiliares.notifier import show_notifier


load_dotenv()
print(load_dotenv)
def abre_conexao_oracle():
    try:
        con_oracle = cx_Oracle.connect(
            user=os.getenv('ORACLE_USER'),
            password=os.getenv('ORACLE_PASSWORD'),
            dsn=os.getenv('ORACLE_DSN')
        )
    except Exception as error:
        print(f"Ocorreu um erro ao executar a instrução SQL: {error}")
        record_log("bot(action)", "erro ao conectar no banco oracle", "falha")
        show_notifier('Ops!', 'Não foi possível conectar no banco, verifique a versão Oracle Client!')
        return None
    return con_oracle


# def abre_conexao_mysql(): 
#     try:
#         # Conecta ao banco MySQL (altere os valores conforme sua configuração)
#         con_mysql = mysql.connector.connect(
#             host="172.16.0.119",
#             user="dev",
#             password="Hm$cd3vp@ss",            
#             database="bi_auxiliar"
#         )
#         return con_mysql        

#     except mysql.connector.Error as error:
#         print(f"Ocorreu um erro ao executar a instrução SQL: {error}")
#         record_log("bot(action)", "erro ao conectar no banco mysql", "falha")
#         notifier.show_notifier('Ops!', 'Erro de conexão mySql.')
#         return
    

# def execute_sql(sql):
#     result = 0
#     sql = sql.lower()
    
#     conexao = abre_conexao_mysql()   
#     cursor = conexao.cursor()       
#     cursor.execute(sql)

#     if cursor.fetchone():
#         result = 1
#     else:
#         result = 0

#     select_find = sql.find('select')

#     # Confirma as alterações no banco de dados (necessário apenas se for uma instrução que modifica os dados)
#     if select_find != 0:
#         conexao.commit()
#         cursor.close()

#     # Fecha a conexão
#     conexao.close()
#     return result