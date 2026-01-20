import time
import schedule
import asyncio
from config import settings
from core.database import init_db, vaga_ja_existe, salvar_vaga

# --- IMPORTAÇÃO DOS ROBÔS ---
from scrapers.site_exemplo import RemoteOkScraper
from scrapers.programathor import ProgramathorScraper 
from services.telegram_bot import TelegramService
from config.logger import logger # <--- Importante: O Logger

# ==============================================================================
# ⚙️ CONFIGURAÇÃO DE FILTROS
# ==============================================================================

TERMOS_IGNORADOS = [
    "senior", "sênior", "sr", "pleno", "lead", "principal", 
    "especialista", "architect", "manager", "coord", "tech lead",
    "staff", "head"
]

TERMOS_OBRIGATORIOS = [
    "estágio", "estagio", "intern", 
    "junior", "júnior", "jr", 
    "trainee", "assistente", "aprendiz"
]

# ==============================================================================
# 🧠 LÓGICA DE PROCESSAMENTO
# ==============================================================================

async def processar_envios(vagas, bot):
    novas_encontradas = 0
    
    for vaga in vagas:
        if vaga_ja_existe(vaga.id_externo):
            continue

        titulo_lower = vaga.titulo.lower()

        # --- FILTRO 1: EXCLUSÃO ---
        if any(termo in titulo_lower for termo in TERMOS_IGNORADOS):
            # logger.info registra no arquivo sem poluir tanto o terminal se não quiser
            logger.info(f"🚫 Bloqueada (Nível Alto): {vaga.titulo}")
            continue

        # --- FILTRO 2: INCLUSÃO ---
        if TERMOS_OBRIGATORIOS:
            tem_termo_alvo = any(termo in titulo_lower for termo in TERMOS_OBRIGATORIOS)
            
            if not tem_termo_alvo:
                logger.info(f"⚠️ Bloqueada (Sem nível definido): {vaga.titulo}")
                continue

        # --- APROVADA ---
        try:
            await bot.enviar_vaga(vaga)
            salvar_vaga(vaga.id_externo)
            novas_encontradas += 1
            logger.info(f"✅ Vaga enviada: {vaga.titulo}") # Log de sucesso
        except Exception as e:
            logger.error(f"❌ Erro ao enviar vaga {vaga.titulo}: {e}") # Log de erro
        
        await asyncio.sleep(1) 
            
    return novas_encontradas

def job():
    logger.info("🔎 Iniciando varredura de vagas...")
    
    bot = TelegramService()
    scrapers = [RemoteOkScraper(), ProgramathorScraper()]
    
    total_novas = 0
    
    for scraper in scrapers:
        try:
            # Logs específicos para cada scraper
            vagas = scraper.buscar_vagas("java")
            novas = asyncio.run(processar_envios(vagas, bot))
            total_novas += novas
        except Exception as e:
            logger.error(f"❌ Falha crítica no scraper {type(scraper).__name__}: {e}")
            
    if total_novas == 0:
        logger.info("😴 Nenhuma vaga nova encontrada neste ciclo.")
    else:
        logger.info(f"🚀 Ciclo finalizado: {total_novas} novas vagas enviadas.")

# ==============================================================================
# 🚀 MAIN
# ==============================================================================

if __name__ == "__main__":
    # Garante que a pasta de logs existe (caso o config/logger.py não tenha criado)
    import os
    if not os.path.exists('logs'):
        os.makedirs('logs')

    logger.info("🤖 SISTEMA DE ALERTA DE VAGAS INICIADO")
    logger.info(f"⏱️  Configurado para rodar a cada {settings.INTERVALO_MINUTOS} minutos.")
    
    init_db()
    job()
    schedule.every(settings.INTERVALO_MINUTOS).minutes.do(job)
    
    while True:
        schedule.run_pending()
        time.sleep(1)