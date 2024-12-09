import subprocess 
import psutil
import os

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

def start_bot():
    """Inicia o bot executável se ele ainda não estiver em execução."""
    bot_pid = is_bot_running()
    if bot_pid:
        print("Bot já em execução. Nenhuma ação necessária.")
        return None  # Bot já está rodando, nada a fazer.

    bot_path = os.path.expanduser(r"C:\Aplicativos\BotScreen\Faturamento\localiza_pac\consulta_pac_v1.0.0.exe")
    if os.path.exists(bot_path):
        print("Iniciando o bot...")
        return subprocess.Popen(bot_path, shell=True)
    else:
        print("Bot não encontrado no caminho especificado.")
        return None

start_bot()