import os
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env para a memória
load_dotenv()

# --- Configurações do Telegram ---
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

# --- Configurações do Banco de Dados ---
# Se não estiver no .env, usa 'vagas.db' como padrão
DB_NAME = os.getenv("DB_NAME", "vagas.db")

# --- Configurações do Scraper ---
# Converte para int, pois env sempre retorna string
try:
    INTERVALO_MINUTOS = int(os.getenv("INTERVALO_MINUTOS", "30"))
except ValueError:
    INTERVALO_MINUTOS = 30 # Fallback de segurança