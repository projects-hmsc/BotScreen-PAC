import os.path
import sys
from notifypy import Notify
import auxiliares.variaveis as v

project_path = os.getcwd()
# Obtém os quatros ultimos digigos do path do projeto
project_version = project_path[-4::]


def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(v.icon_path)

    return os.path.join(base_path, relative_path)



def show_notifier(title, str_msg):
    notification = Notify()
    notification.title = title
    notification.message = str_msg
    notification.application_name = "Bot-Screen-v1.2"
    notification.icon =  resource_path(v.icon_path)    
    notification.send()