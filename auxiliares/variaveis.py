import os
import getpass

list_param = {}
status = False
error = False
sw = False
msg = ''
pid = ''
call_origem =''
tipo_status = ''
BASEUSER_DIR = os.path.expanduser('~')
app_path = os.path.join(BASEUSER_DIR, 'PYCHARMPROJECTS','BOTSCREEN','FATURAMENTO','FATURAMENTO','CONSULTA_ORCAMENTO_PAC')
file_name = os.path.join(app_path,'envios_imatec.xlsx')
file_log = os.path.join(app_path,'log','log.csv')
icon_path = os.path.join(app_path,'assets','robo_notifier.png')
driver_path = os.path.join(app_path,'chromedriver.exe')
file_path = app_path
usuario = getpass.getuser()
lis = object
# USADO PARA QUANDO FOR SETAR A PASTA DESTINO PARA DOWNLOAD
caminho = os.path.join(app_path, 'downloads','demonstrativos')
prefs = {'download.default_directory': caminho}

#C:\Users\flavio.pinheiro\PycharmProjects\botscreen\FATURAMENTO\FATURAMENTO\CONSULTA_ORCAMENTO_PAC