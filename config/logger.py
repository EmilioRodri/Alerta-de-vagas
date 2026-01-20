import logging
import os
import sys

# Cria a pasta logs se não existir
if not os.path.exists('logs'):
    os.makedirs('logs')

# --- CORREÇÃO PARA WINDOWS ---
# Força o console a aceitar UTF-8 (evita erro ao imprimir emojis na tela)
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

# Cria o objeto Logger
logger = logging.getLogger("VagaHunter")
logger.setLevel(logging.INFO)

# Formato da mensagem
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

# Evita duplicar logs se o arquivo for importado mais de uma vez
if not logger.hasHandlers():
    # 1. Handler de Arquivo (AQUI ESTÁ O TRUQUE: encoding='utf-8')
    # Isso permite salvar emojis no arquivo app.log sem quebrar
    file_handler = logging.FileHandler('logs/app.log', encoding='utf-8')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # 2. Handler de Console (Terminal)
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)