import telegram
from config import settings
from models.vaga import Vaga

class TelegramService:
    def __init__(self):
        self.token = settings.TELEGRAM_TOKEN
        self.chat_id = settings.CHAT_ID
        self.bot = telegram.Bot(token=self.token)

    async def enviar_vaga(self, vaga: Vaga):
        """
        Envia uma mensagem formatada para o canal/chat configurado.
        É uma função ASYNC, precisa ser aguardada (await).
        """
        if not self.token or not self.chat_id:
            print("⚠️ Aviso: Token ou Chat ID do Telegram não configurados.")
            return

        # Formatação em Markdown para ficar bonito no celular
        mensagem = (
            f"🚨 **ALERTA DE VAGA** 🚨\n\n"
            f"🏢 **Empresa:** {vaga.empresa}\n"
            f"💼 **Cargo:** {vaga.titulo}\n"
            f"📍 **Local:** {vaga.localizacao}\n\n"
            f"🔗 [Clique aqui para aplicar]({vaga.link})"
        )

        try:
            # parse_mode='Markdown' permite usar negrito e links
            await self.bot.send_message(chat_id=self.chat_id, text=mensagem, parse_mode='Markdown')
            print(f"📨 Notificação enviada: {vaga.titulo}")
        except Exception as e:
            print(f"❌ Erro ao enviar telegram: {e}")